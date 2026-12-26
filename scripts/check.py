"""Bootstrap pinned tools, verify generated code and test both packaged artifacts."""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
import tempfile
import time
from concurrent.futures import Future, ThreadPoolExecutor
from pathlib import Path

from _uv import ATTEMPTS, executable

ROOT = Path(__file__).resolve().parents[1]
LOCK = ROOT / "requirements-dev.txt"


def python_at(directory: Path) -> Path:
    return directory / ("Scripts/python.exe" if os.name == "nt" else "bin/python")


def resolve_uv_cache_dir(inherited: str | None) -> Path:
    if inherited:
        candidate = Path(inherited)
        try:
            candidate.mkdir(parents=True, exist_ok=True)
            if os.access(candidate, os.W_OK):
                return candidate
        except OSError:
            pass
    return ROOT / ".tools/cache"


def command(*args: str, cwd: Path = ROOT, no_bytecode: bool = False) -> None:
    env = dict(os.environ)
    for name in ("PYTHONPATH", "PYTHONHOME", "PROOFLINE_TOKEN"):
        env.pop(name, None)
    inherited_cache = env.get("UV_CACHE_DIR")
    for name in tuple(env):
        if name.startswith("UV_"):
            env.pop(name)
    env["PYTHONNOUSERSITE"] = "1"
    if no_bytecode:
        env["PYTHONDONTWRITEBYTECODE"] = "1"
    env["UV_CACHE_DIR"] = str(resolve_uv_cache_dir(inherited_cache))
    env["UV_PYTHON_INSTALL_DIR"] = str(ROOT / ".tools/python")
    env["UV_NO_PROGRESS"] = "1"
    subprocess.run(list(args), check=True, cwd=cwd, env=env)


def run(python: Path, *args: str, cwd: Path = ROOT, no_bytecode: bool = False) -> None:
    command(str(python), *args, cwd=cwd, no_bytecode=no_bytecode)


def dependencies(uv: Path, python: Path) -> None:
    """Install the locked packages from PyPI, the only installs here that use the network."""
    for attempt in range(1, ATTEMPTS + 1):
        try:
            command(
                str(uv),
                "--no-config",
                "pip",
                "install",
                "--python",
                str(python),
                "--require-hashes",
                "--only-binary=:all:",
                "--index-url",
                "https://pypi.org/simple",
                "-r",
                str(LOCK),
            )
            return
        except subprocess.CalledProcessError:
            if attempt == ATTEMPTS:
                raise
            print(f"PyPI install attempt {attempt} failed; retrying.", file=sys.stderr)
            time.sleep(2**attempt)


def smoke_artifact(uv: Path, runtime: str, workspace: Path, index: int, artifact: Path) -> None:
    installed = workspace / f"installed-{index}"
    command(str(uv), "--no-config", "venv", "--python", runtime, str(installed))
    installed_python = python_at(installed)
    dependencies(uv, installed_python)
    command(
        str(uv),
        "--no-config",
        "pip",
        "install",
        "--python",
        str(installed_python),
        "--no-deps",
        "--no-build-isolation",
        str(artifact),
        cwd=workspace,
    )
    run(
        installed_python,
        "-I",
        str(ROOT / "scripts/install_smoke.py"),
        cwd=workspace,
        no_bytecode=True,
    )


def build_and_smoke(uv: Path, runtime: str, python: Path, workspace: Path, dist: Path) -> None:
    run(python, "-m", "build", "--no-isolation", "--outdir", str(dist), no_bytecode=True)
    artifacts = sorted(dist.iterdir())
    if len(artifacts) != 2 or {path.suffix for path in artifacts} != {".whl", ".gz"}:
        raise SystemExit("The build must produce one wheel and one source distribution.")
    with ThreadPoolExecutor(max_workers=2) as pool:
        futures: list[tuple[str, Future[None]]] = [
            (
                artifact.name,
                pool.submit(smoke_artifact, uv, runtime, workspace, index, artifact),
            )
            for index, artifact in enumerate(artifacts)
        ]
        failures = collect_failures(futures)
    if failures:
        raise SystemExit("; ".join(failures))


def collect_failures(futures: list[tuple[str, Future[None]]]) -> list[str]:
    failures: list[str] = []
    for label, future in futures:
        try:
            future.result()
        except (Exception, SystemExit) as error:
            failures.append(f"{label}: {error}")
    return failures


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prepare", action="store_true")
    parser.add_argument("--artifacts", type=Path)
    args = parser.parse_args()
    if args.prepare and args.artifacts is not None:
        parser.error("--prepare and --artifacts are mutually exclusive")
    artifacts_path = args.artifacts.resolve() if args.artifacts is not None else None
    if artifacts_path is not None:
        if artifacts_path.exists() or args.artifacts.is_symlink():
            parser.error("--artifacts requires a fresh, nonexisting directory")
        artifacts_path.mkdir(parents=True)
    uv = executable(ROOT / ".tools")
    runtime = sys.executable if sys.version_info >= (3, 11) else "3.13.12"
    if args.prepare:
        prepared = ROOT / ".venv"
        command(str(uv), "--no-config", "venv", "--clear", "--python", runtime, str(prepared))
        python = python_at(prepared)
        dependencies(uv, python)
        command(
            str(uv),
            "--no-config",
            "pip",
            "install",
            "--python",
            str(python),
            "--no-deps",
            "--no-build-isolation",
            str(ROOT),
        )
        print("Python SDK wheel prepared in python/.venv for real-server integration.")
        return
    with tempfile.TemporaryDirectory(prefix="proofline-sdk-check-") as temporary:
        workspace = Path(temporary)
        tools = workspace / "tools"
        command(str(uv), "--no-config", "venv", "--python", runtime, str(tools))
        python = python_at(tools)
        dependencies(uv, python)
        dist = artifacts_path if artifacts_path is not None else workspace / "dist"
        mypy_cache = workspace / "mypy-cache"
        pytest_cache = workspace / "pytest-cache"
        mcp_types_test = "test_mcp_public_types_accept_legacy_and_targeted_calls"
        deadline_filter = (
            "test_body_stream_deadline_does_not_turn_authority_into_timeout"
            " or test_streaming_and_resolution_keep_deadline_outcomes_explicit"
        )
        # Main CI lowers this in bin/gate-saas, where other suites share the machine.
        workers = int(os.environ.get("PROOFLINE_SDK_WORKERS", "10"))
        with ThreadPoolExecutor(max_workers=workers) as pool:
            futures: list[tuple[str, Future[None]]] = [
                (
                    "generate",
                    pool.submit(run, python, "scripts/generate.py", "--check", no_bytecode=True),
                ),
                ("contracts", pool.submit(run, python, "scripts/contracts.py", no_bytecode=True)),
                (
                    "ruff check",
                    pool.submit(
                        run, python, "-m", "ruff", "check", "--no-cache", ".", no_bytecode=True
                    ),
                ),
                (
                    "ruff format",
                    pool.submit(
                        run,
                        python,
                        "-m",
                        "ruff",
                        "format",
                        "--no-cache",
                        "--check",
                        ".",
                        no_bytecode=True,
                    ),
                ),
                (
                    "mypy",
                    pool.submit(
                        run,
                        python,
                        "-m",
                        "mypy",
                        "--cache-dir",
                        str(mypy_cache),
                        "proofline",
                        "scripts",
                        no_bytecode=True,
                    ),
                ),
                (
                    "pytest generated",
                    pool.submit(
                        run,
                        python,
                        "-m",
                        "pytest",
                        "-q",
                        "-o",
                        f"cache_dir={pytest_cache}-generated",
                        "tests/test_generated_operation.py",
                        no_bytecode=True,
                    ),
                ),
                (
                    "pytest mcp types",
                    pool.submit(
                        run,
                        python,
                        "-m",
                        "pytest",
                        "-q",
                        "-o",
                        f"cache_dir={pytest_cache}-mcp-types",
                        "tests/test_http.py",
                        "-k",
                        mcp_types_test,
                        no_bytecode=True,
                    ),
                ),
                (
                    "pytest deadlines",
                    pool.submit(
                        run,
                        python,
                        "-m",
                        "pytest",
                        "-q",
                        "-o",
                        f"cache_dir={pytest_cache}-deadlines",
                        "tests/test_http.py",
                        "-k",
                        deadline_filter,
                        no_bytecode=True,
                    ),
                ),
                (
                    "pytest http and exports",
                    pool.submit(
                        run,
                        python,
                        "-m",
                        "pytest",
                        "-q",
                        "-o",
                        f"cache_dir={pytest_cache}-rest",
                        "--ignore=tests/test_generated_operation.py",
                        "-k",
                        f"not ({mcp_types_test} or {deadline_filter})",
                        no_bytecode=True,
                    ),
                ),
                (
                    "build and install smoke",
                    pool.submit(build_and_smoke, uv, runtime, python, workspace, dist),
                ),
            ]
            failures = collect_failures(futures)
        if failures:
            raise SystemExit("; ".join(failures))
    print("Python SDK generation, HTTP contracts, wheel and source installs passed.")


if __name__ == "__main__":
    main()
