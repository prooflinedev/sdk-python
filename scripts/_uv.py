"""Use uv 0.13.8, verifying the official release archive before execution."""

from __future__ import annotations

import hashlib
import io
import platform
import shutil
import subprocess
import tarfile
from pathlib import Path
from urllib.request import urlopen

VERSION = "0.13.8"
# https://github.com/astral-sh/uv/releases/tag/0.13.8
CHECKSUMS = {
    "aarch64-apple-darwin": "6b71028a6b904f2ae3340ef52e595512de807d06c0a20eaef2f692581b246558",
    "x86_64-apple-darwin": "a04c2ffeac28b2003a2c13caf538ab425fcd7def3e4a41571f4a8fb370a66af3",
    "aarch64-unknown-linux-gnu": "74f2f5c6024d397481db228db8fc25eed420db192243f88438c118e7e013e585",
    "x86_64-unknown-linux-gnu": "5acfd9177cfecf0bf87578f059728215ccc884388988f55f7a65041b57387d91",
}


def matching(executable: Path) -> bool:
    try:
        result = subprocess.run(
            [str(executable), "--version"], capture_output=True, text=True, check=True, timeout=10
        )
        return result.stdout.split()[1] == VERSION
    except (OSError, subprocess.SubprocessError, IndexError):
        return False


def executable(tools: Path) -> Path:
    installed = shutil.which("uv")
    if installed is not None and matching(Path(installed)):
        return Path(installed)
    architecture = {"arm64": "aarch64", "aarch64": "aarch64", "x86_64": "x86_64"}.get(
        platform.machine()
    )
    system = {"Darwin": "apple-darwin", "Linux": "unknown-linux-gnu"}.get(platform.system())
    target = f"{architecture}-{system}"
    if target not in CHECKSUMS:
        raise SystemExit(f"Install uv {VERSION} to run the gate on this bootstrap platform.")
    tools.mkdir(parents=True, exist_ok=True)
    archive = tools / f"uv-{VERSION}-{target}.tar.gz"
    if not archive.exists():
        url = f"https://github.com/astral-sh/uv/releases/download/{VERSION}/uv-{target}.tar.gz"
        with urlopen(url, timeout=30) as response:
            content = response.read(64 * 1024 * 1024)
        if hashlib.sha256(content).hexdigest() != CHECKSUMS[target]:
            raise SystemExit("The uv release archive does not match the pinned official checksum.")
        archive.write_bytes(content)
    content = archive.read_bytes()
    if hashlib.sha256(content).hexdigest() != CHECKSUMS[target]:
        raise SystemExit("The cached uv archive does not match the pinned official checksum.")
    binary = tools / f"uv-{VERSION}-{target}"
    with tarfile.open(fileobj=io.BytesIO(content), mode="r:gz") as package:
        member = package.getmember(f"uv-{target}/uv")
        if not member.isfile():
            raise SystemExit("The verified uv archive has no regular uv executable.")
        source = package.extractfile(member)
        if source is None:
            raise SystemExit("The verified uv archive has no uv executable.")
        with source:
            binary.write_bytes(source.read())
    binary.chmod(0o755)
    if not matching(binary):
        raise SystemExit("The verified uv executable has an unexpected version.")
    return binary
