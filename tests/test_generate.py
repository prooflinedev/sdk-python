"""Generation gives the same bytes whatever the machine's text encoding and line endings."""

import importlib.util
import os
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize("command", [["generate.py", "--check"], ["contracts.py"]])
def test_scripts_do_not_depend_on_the_locale_encoding(command: list[str]) -> None:
    # Windows defaults to a legacy code page. The C locale gives ASCII elsewhere,
    # once Python is stopped from switching to UTF-8 by itself.
    env = {name: value for name, value in os.environ.items() if name != "PYTHONUTF8"}
    env.update({"LC_ALL": "C", "PYTHONCOERCECLOCALE": "0"})
    script, *arguments = command
    result = subprocess.run(
        [sys.executable, "-X", "utf8=0", f"scripts/{script}", *arguments],
        cwd=ROOT,
        env=env,
        capture_output=True,
        encoding="utf-8",
        errors="replace",
    )
    assert result.returncode == 0, result.stderr


def test_generated_python_is_formatted_with_lf(tmp_path: Path) -> None:
    spec = importlib.util.spec_from_file_location("generate", ROOT / "scripts/generate.py")
    assert spec is not None and spec.loader is not None
    generate = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(generate)
    (tmp_path / "model.py").write_bytes(b"a = 1\r\nb = 2\r\n")
    generate.format_python(tmp_path)
    assert (tmp_path / "model.py").read_bytes() == b"a = 1\nb = 2\n"
