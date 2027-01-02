"""The gate bootstraps its pinned uv on Windows as well as on macOS and Linux."""

import hashlib
import importlib.util
import io
import tarfile
import zipfile
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/_uv.py"
spec = importlib.util.spec_from_file_location("_uv", SCRIPT)
assert spec is not None and spec.loader is not None
uv = importlib.util.module_from_spec(spec)
spec.loader.exec_module(uv)


def windows_zip(name: str = "uv.exe") -> bytes:
    archive = io.BytesIO()
    with zipfile.ZipFile(archive, "w") as package:
        package.writestr(name, b"uv")
    return archive.getvalue()


def unix_tar(target: str) -> bytes:
    archive = io.BytesIO()
    with tarfile.open(fileobj=archive, mode="w:gz") as package:
        member = tarfile.TarInfo(f"uv-{target}/uv")
        member.size = 2
        package.addfile(member, io.BytesIO(b"uv"))
    return archive.getvalue()


@pytest.mark.parametrize(
    ("system", "machine", "target", "suffix", "extension"),
    [
        ("Windows", "AMD64", "x86_64-pc-windows-msvc", ".zip", ".exe"),
        ("Windows", "ARM64", "aarch64-pc-windows-msvc", ".zip", ".exe"),
        ("Linux", "x86_64", "x86_64-unknown-linux-gnu", ".tar.gz", ""),
        ("Darwin", "arm64", "aarch64-apple-darwin", ".tar.gz", ""),
    ],
)
def test_bootstrap_installs_the_release_for_the_platform(
    system: str,
    machine: str,
    target: str,
    suffix: str,
    extension: str,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    assert target in uv.CHECKSUMS
    content = windows_zip() if system == "Windows" else unix_tar(target)
    requested: list[str] = []

    def urlopen(url: str, timeout: int) -> io.BytesIO:
        requested.append(url)
        return io.BytesIO(content)

    monkeypatch.setattr(uv.shutil, "which", lambda name: None)
    monkeypatch.setattr(uv.platform, "system", lambda: system)
    monkeypatch.setattr(uv.platform, "machine", lambda: machine)
    monkeypatch.setattr(uv, "urlopen", urlopen)
    monkeypatch.setattr(uv, "matching", lambda executable: True)
    monkeypatch.setitem(uv.CHECKSUMS, target, hashlib.sha256(content).hexdigest())

    binary = uv.executable(tmp_path)

    assert requested == [
        f"https://github.com/astral-sh/uv/releases/download/{uv.VERSION}/uv-{target}{suffix}"
    ]
    assert binary == tmp_path / f"uv-{uv.VERSION}-{target}{extension}"
    assert binary.read_bytes() == b"uv"


def test_a_cached_windows_archive_with_a_wrong_checksum_is_not_unpacked(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    target = "x86_64-pc-windows-msvc"
    monkeypatch.setattr(uv.shutil, "which", lambda name: None)
    monkeypatch.setattr(uv.platform, "system", lambda: "Windows")
    monkeypatch.setattr(uv.platform, "machine", lambda: "AMD64")
    (tmp_path / f"uv-{uv.VERSION}-{target}.zip").write_bytes(windows_zip())
    with pytest.raises(SystemExit, match="cached uv archive does not match"):
        uv.executable(tmp_path)
    assert not (tmp_path / f"uv-{uv.VERSION}-{target}.exe").exists()


def test_a_windows_archive_without_uv_is_refused() -> None:
    with pytest.raises(SystemExit, match="has no uv executable"):
        uv.unpack(windows_zip("other.exe"), "x86_64-pc-windows-msvc")


def test_an_unsupported_platform_is_told_to_install_uv(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(uv.shutil, "which", lambda name: None)
    monkeypatch.setattr(uv.platform, "system", lambda: "Windows")
    monkeypatch.setattr(uv.platform, "machine", lambda: "x86")
    with pytest.raises(SystemExit, match=f"Install uv {uv.VERSION}"):
        uv.executable(tmp_path)
