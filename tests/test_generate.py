"""Generation gives the same bytes whatever the machine's text encoding and line endings."""

import importlib.util
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Any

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


def test_browser_only_operations_are_skipped() -> None:
    spec = importlib.util.spec_from_file_location("generate", ROOT / "scripts/generate.py")
    assert spec is not None and spec.loader is not None
    generate = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(generate)

    def operation(
        operation_id: str, security: list[dict[str, list[str]]] | None = None
    ) -> dict[str, Any]:
        result: dict[str, Any] = {
            "operationId": operation_id,
            "responses": {
                "200": {
                    "description": "ok",
                    "content": {"application/json": {"schema": {"type": "object"}}},
                }
            },
        }
        if security is not None:
            result["security"] = security
        return result

    document = {
        "paths": {
            "/browser": {"get": operation("browser_only", [{"browserSession": []}])},
            "/bearer": {"get": operation("bearer_only", [{"bearerAuth": []}])},
            "/both": {
                "get": operation(
                    "bearer_or_browser",
                    [{"browserSession": []}, {"bearerAuth": []}],
                )
            },
            "/public": {"get": operation("unauthenticated")},
        }
    }

    filtered = generate.json_operations(document)
    exposed = {
        operation["operationId"]
        for item in filtered["paths"].values()
        for method, operation in item.items()
        if method in generate.HTTP_METHODS
    }
    assert exposed == {"bearer_only", "bearer_or_browser", "unauthenticated"}

    public_document = json.loads((ROOT / "openapi.public.json").read_text(encoding="utf-8"))
    browser_only = {
        operation["operationId"]
        for item in public_document["paths"].values()
        for method, operation in item.items()
        if method in generate.HTTP_METHODS
        and "operationId" in operation
        and not generate.supports_bearer_auth(operation)
    }
    assert {
        "delete_my_notification_google_link",
        "list_organization_api_keys",
        "start_my_notification_google_link",
    } <= browser_only
    generated = {
        path.stem
        for path in (ROOT / "proofline/_generated/api").glob("*/*.py")
        if path.name != "__init__.py"
    }
    assert not browser_only & generated
