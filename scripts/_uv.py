"""Use uv 0.14.0, verifying the official release archive before execution."""

from __future__ import annotations

import hashlib
import io
import os
import platform
import shutil
import subprocess
import tarfile
import tempfile
import time
from http.client import HTTPException
from pathlib import Path
from urllib.request import urlopen

VERSION = "0.14.0"
ATTEMPTS = 3
# https://github.com/astral-sh/uv/releases/tag/0.14.0
CHECKSUMS = {
    "aarch64-apple-darwin": "9f29a3f22aff771cb5695eb5e3f77e359177e6d09ea0278b0aa3928ec6b63fb1",
    "x86_64-apple-darwin": "07fdb9ee2c47f75a690aa112499a47795d16f4d4c6003e1fb039d129a7f75f45",
    "aarch64-unknown-linux-gnu": "8c02faed8eca1fba99194a9ee56c4795ff78d894bb28559cc2898257d7a88fef",
    "x86_64-unknown-linux-gnu": "5ef099434875a9c9178db4c6d058b829f9b0619aaf9258ee38dec848acc216b9",
}


def matching(executable: Path) -> bool:
    try:
        result = subprocess.run(
            [str(executable), "--version"], capture_output=True, text=True, check=True, timeout=10
        )
        return result.stdout.split()[1] == VERSION
    except (OSError, subprocess.SubprocessError, IndexError):
        return False


def replace(path: Path, content: bytes, mode: int) -> None:
    """Write PATH whole or not at all, so an interrupted or parallel run never leaves part of it."""
    descriptor, name = tempfile.mkstemp(dir=path.parent, prefix=f".{path.name}.")
    temporary = Path(name)
    try:
        with os.fdopen(descriptor, "wb") as stream:
            stream.write(content)
        temporary.chmod(mode)
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)


def download(url: str, checksum: str) -> bytes:
    for attempt in range(1, ATTEMPTS + 1):
        try:
            with urlopen(url, timeout=30) as response:
                content: bytes = response.read(64 * 1024 * 1024)
            if hashlib.sha256(content).hexdigest() == checksum:
                return content
            # A connection that closes early also ends here, with part of the archive.
            problem = "The uv release archive does not match the pinned official checksum."
        except (OSError, HTTPException) as error:
            problem = f"The uv release archive did not download: {error}"
        if attempt < ATTEMPTS:
            time.sleep(2**attempt)
    raise SystemExit(problem)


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
        replace(archive, download(url, CHECKSUMS[target]), 0o644)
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
            replace(binary, source.read(), 0o755)
    if not matching(binary):
        raise SystemExit("The verified uv executable has an unexpected version.")
    return binary
