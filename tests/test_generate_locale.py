"""The GCP constructor rewrite keeps the file text whatever the locale is."""

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_gcp_constructor_rewrite_keeps_utf8_text_under_a_c_locale(tmp_path: Path) -> None:
    # keep_gcp_constructor rewrites a committed model. Under a non-UTF-8 locale
    # its reads and writes must still use UTF-8 and LF, like every other step.
    model = tmp_path / "create_gcp_connection.py"
    model.write_bytes(
        (
            '"""A docstring that keeps \u00a7 in the generated model."""\n'
            "\n"
            "@define\n"
            "class CreateGcpConnection:\n"
            "    environment_id: str\n"
            "    project_id: str\n"
            "    project_number: str\n"
            "    cluster_location: str\n"
            "    cluster_name: str\n"
        ).encode("utf-8")
    )
    script = (
        "import importlib.util, sys\n"
        "from pathlib import Path\n"
        "spec = importlib.util.spec_from_file_location('generate', sys.argv[1])\n"
        "module = importlib.util.module_from_spec(spec)\n"
        "spec.loader.exec_module(module)\n"
        "module.keep_gcp_constructor(Path(sys.argv[2]))\n"
    )
    env = {name: value for name, value in os.environ.items() if name != "PYTHONUTF8"}
    env.update({"LC_ALL": "C", "PYTHONCOERCECLOCALE": "0"})
    result = subprocess.run(
        [
            sys.executable,
            "-X",
            "utf8=0",
            "-c",
            script,
            str(ROOT / "scripts/generate.py"),
            str(model),
        ],
        cwd=ROOT,
        env=env,
        capture_output=True,
        encoding="utf-8",
        errors="replace",
    )
    assert result.returncode == 0, result.stderr
    written = model.read_bytes()
    assert "\u00a7".encode() in written
    assert b"\r\n" not in written
