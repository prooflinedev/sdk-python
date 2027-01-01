"""Generate the typed API from the committed public document."""

from __future__ import annotations

import argparse
import ast
import importlib.metadata
import json
import shutil
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path

VERSION = "0.30.0"
RUFF_VERSION = "0.17.8"
ROOT = Path(__file__).resolve().parents[1]
DOCUMENT = ROOT / "openapi.public.json"
OUTPUT = ROOT / "proofline" / "_generated"
HTTP_METHODS = {"get", "put", "post", "delete", "options", "head", "patch", "trace"}


def supports_bearer_auth(operation: dict) -> bool:
    security = operation.get("security")
    if security is None:
        return True
    return any("bearerAuth" in requirement for requirement in security)


def json_operations(document: dict) -> dict:
    """Keep JSON callers; the one metadata stream uses its public HTTP contract."""
    paths = {}
    for path, item in document["paths"].items():
        operations = {}
        for method, operation in item.items():
            if method not in HTTP_METHODS:
                continue
            if not supports_bearer_auth(operation):
                continue
            success: dict = next(
                (
                    response
                    for status, response in operation["responses"].items()
                    if status.isdigit() and 200 <= int(status) < 300
                ),
                {},
            )
            media = success.get("content", {})
            if operation.get("operationId") == "export_reviews":
                rows = (
                    document.get("components", {})
                    .get("schemas", {})
                    .get("ExportRow", {})
                    .get("anyOf", [])
                )
                if (
                    path != "/api/v1/organizations/{org_id}/exports/{dataset}"
                    or method != "get"
                    or set(media) != {"application/x-ndjson", "text/csv"}
                    or any(
                        value.get("schema", {}).get("$ref")
                        != "#/components/schemas/ReviewsMetadataStream"
                        or value.get("x-proofline-row-schema", {}).get("$ref")
                        != "#/components/schemas/ExportRow"
                        for value in media.values()
                    )
                    or not isinstance(rows, list)
                    or len(rows) != 5
                    or any(not isinstance(row, dict) or set(row) != {"$ref"} for row in rows)
                    or {row["$ref"] for row in rows}
                    != {
                        "#/components/schemas/ReviewsExportRow",
                        "#/components/schemas/FindingOutcomesExportRow",
                        "#/components/schemas/FindingValidationsExportRow",
                        "#/components/schemas/SpendExportRow",
                        "#/components/schemas/FindingsExportRow",
                    }
                ):
                    raise SystemExit(
                        "export_reviews requires its declared metadata stream and row schemas"
                    )
                continue
            if set(media) != {"application/json"}:
                raise SystemExit("JSON convenience generation requires a named JSON response")
            operations[method] = operation
        if operations:
            paths[path] = {**{k: v for k, v in item.items() if k not in HTTP_METHODS}, **operations}
    return {**document, "paths": paths}


def generate(destination: Path) -> None:
    if importlib.metadata.version("openapi-python-client") != VERSION:
        raise SystemExit(f"Generation requires openapi-python-client=={VERSION}.")
    if importlib.metadata.version("ruff") != RUFF_VERSION:
        raise SystemExit(f"Generation requires ruff=={RUFF_VERSION}.")
    document = json.loads(DOCUMENT.read_text(encoding="utf-8"))
    # The pinned generator emits a model's optional constructor arguments in
    # schema property order, and callers pass earlier ones positionally. Keep
    # each committed model's order and append fields it lacks (#56383).
    keep_committed_order(document["components"]["schemas"], committed_fields(OUTPUT / "models"))
    # The server adds gaps, states and results within a minor version. A
    # pinned SDK returns one it does not list as its string, which callers
    # read as not established, instead of failing the whole deploy read.
    for name in ("DeployVerificationGap", "DeployCoverageState", "DeployCheckResult"):
        document["components"]["schemas"][name]["oneOf"].append({"type": "string"})
    # A major version can add a review cause, and one review carrying it
    # would fail a whole review page. The string comes last, so a known
    # cause still parses as its own value.
    schemas = document["components"]["schemas"]
    schemas["CountedCause"]["anyOf"].append({"type": "string"})
    for name in ("ReviewSummary", "CustomerReviewDetail"):
        causes = schemas[name]["properties"]["incomplete_causes"]
        causes["items"] = {"anyOf": [causes["items"], {"type": "string"}]}
    with tempfile.TemporaryDirectory(prefix="proofline-json-contract-") as temporary:
        json_document = Path(temporary) / "openapi.json"
        json_document.write_text(json.dumps(json_operations(document)), encoding="utf-8")
        generate_json(destination, json_document)


def committed_fields(models: Path) -> dict[str, list[str]]:
    """Each committed model's attribute names, in constructor order."""
    fields: dict[str, list[str]] = {}
    for path in sorted(models.glob("*.py")):
        for node in ast.parse(path.read_bytes()).body:
            if isinstance(node, ast.ClassDef):
                fields[node.name] = [
                    item.target.id
                    for item in node.body
                    if isinstance(item, ast.AnnAssign)
                    and isinstance(item.target, ast.Name)
                    and item.target.id != "additional_properties"
                ]
    return fields


def keep_committed_order(schemas: dict, committed: dict[str, list[str]]) -> None:
    """Order each schema's properties as its committed model, new ones last."""
    from openapi_python_client.strings import ClassName, PythonIdentifier

    prefix = "field_"
    for name, schema in schemas.items():
        properties = schema.get("properties")
        order = committed.get(str(ClassName(name, prefix)))
        if not properties or order is None:
            continue
        rank = {field: index for index, field in enumerate(order)}
        schema["properties"] = dict(
            sorted(
                properties.items(),
                key=lambda item: rank.get(str(PythonIdentifier(item[0], prefix)), len(rank)),
            )
        )


def keep_gcp_constructor(model: Path) -> None:
    """Keep the original positional GKE arguments when cluster fields become optional."""
    source = model.read_text()
    lines = source.splitlines(keepends=True)
    cls = next(node for node in ast.parse(source).body if isinstance(node, ast.ClassDef))
    fields = [node for node in cls.body if isinstance(node, ast.AnnAssign)]
    project = ["environment_id", "project_id", "project_number"]
    cluster = ["cluster_location", "cluster_name"]
    if [ast.unparse(field.target) for field in fields[:5]] != project + cluster:
        raise SystemExit("The pinned CreateGcpConnection constructor has changed.")

    # attrs requires defaults after the first optional argument. A raising
    # factory keeps the three project arguments mandatory at runtime.
    start = fields[0].lineno - 1
    lines[start : fields[4].end_lineno] = [
        *(lines[field.lineno - 1] for field in fields[3:5]),
        *(
            f"    {ast.unparse(field)} = _attrs_field(factory=_missing_project)\n"
            for field in fields[:3]
        ),
    ]
    lines[cls.decorator_list[0].lineno - 1 : cls.decorator_list[0].lineno - 1] = [
        "def _missing_project() -> Never:\n",
        '    raise TypeError("GCP requires environment_id, project_id and project_number")\n\n',
    ]
    lines.insert(1, "from typing import Never\nfrom attrs import field as _attrs_field\n")
    model.write_text("".join(lines))


def check_version() -> None:
    document = json.loads(DOCUMENT.read_text(encoding="utf-8"))
    metadata = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    version = tomllib.loads(metadata)["project"]["version"]
    package_version = tuple(map(int, version.split(".")))
    api_version = tuple(map(int, document["info"]["version"].split(".")))
    if package_version[:2] != api_version[:2] or package_version[2] < api_version[2]:
        raise SystemExit(
            "The SDK must follow the public API major/minor and not precede its patch."
        )


def generate_json(destination: Path, document: Path) -> None:
    from jinja2 import ChoiceLoader, DictLoader
    from openapi_python_client import Config, GeneratorData, GeneratorError, MetaType, Project
    from openapi_python_client.config import ConfigFile
    from openapi_python_client.schema.untrusted_string import UntrustedString
    from openapi_python_client.strings import PythonIdentifier

    config = Config.from_sources(
        config_file=ConfigFile.load_from_path(ROOT / "generator.json"),
        meta_type=MetaType.NONE,
        document_source=document,
        file_encoding="utf-8",
        overwrite=False,
        output_path=destination,
    )
    spec = json.loads(document.read_bytes())
    data = GeneratorData.from_dict(spec, config=config)
    if isinstance(data, GeneratorError):
        raise SystemExit(data)
    project = Project(openapi=data, config=config, custom_template_path=ROOT / "templates")
    # The pinned generator types UUID parameters, but does not serialize UUID
    # headers to the text that httpx2 requires. Keep its other UUID macros.
    template = "property_templates/uuid_property.py.jinja"
    loader = project.env.loader
    assert loader is not None
    source, _, _ = loader.get_source(project.env, template)
    project.env.loader = ChoiceLoader(
        [
            DictLoader(
                {
                    template: source
                    + "\n{% macro transform_header(source) %}str({{ source }}){% endmacro %}\n",
                }
            ),
            loader,
        ]
    )
    if errors := project.build():
        raise SystemExit(errors)
    keep_gcp_constructor(destination / "models/create_gcp_connection.py")

    # Existing public adapters keep their signatures, pagination and stream behavior.
    clients = ast.parse((ROOT / "proofline/client.py").read_bytes())
    custom = {
        cls.name: {
            method.name
            for method in cls.body
            if isinstance(method, (ast.FunctionDef, ast.AsyncFunctionDef))
        }
        for cls in clients.body
        if isinstance(cls, ast.ClassDef)
    }
    endpoints = [
        (tag, endpoint)
        for tag, group in sorted(data.endpoint_collections_by_tag.items())
        for endpoint in sorted(group.endpoints, key=lambda operation: operation.name)
    ]
    etag_operations = {
        PythonIdentifier(UntrustedString(operation["operationId"]), prefix=config.field_prefix)
        for item in spec["paths"].values()
        for method, operation in item.items()
        if method in HTTP_METHODS and "operationId" in operation
        if any(
            (status == "2XX" or (len(status) == 3 and status.isdigit() and status.startswith("2")))
            and any(name.lower() == "etag" for name in response.get("headers", {}))
            for status, response in operation["responses"].items()
        )
    }
    not_modified_operations = {
        PythonIdentifier(UntrustedString(operation["operationId"]), prefix=config.field_prefix)
        for item in spec["paths"].values()
        for method, operation in item.items()
        if method in HTTP_METHODS and "operationId" in operation and "304" in operation["responses"]
    }
    facade = project.env.get_template("operations.py.jinja").render(
        endpoints=endpoints,
        sync=custom["ProoflineClient"],
        asynchronous=custom["AsyncProoflineClient"],
        etag_operations=etag_operations,
        not_modified_operations=not_modified_operations,
    )
    (destination / "api/operations.py").write_text(facade, encoding="utf-8")
    # Keep both contract modules, but the public request_review adapters use v2.
    for name, path in (
        (
            "request_review",
            "/api/v1/organizations/{org_id}/repositories/{repo_id}/pull-requests/{number}/review",
        ),
        ("request_pull_review", "/v2/orgs/{org_id}/repos/{repo_id}/pulls/{number}/reviews"),
    ):
        operation = spec["paths"][path]["post"]
        if (
            operation["operationId"] != name
            or operation.get("x-proofline-token-scope") != "reviews:request"
        ):
            raise SystemExit(f"POST {path} must expose {name} with reviews:request.")
        body = operation.get("requestBody", {})
        if (
            body.get("required", False)
            or set(body.get("content", {})) != {"application/json"}
            or body["content"]["application/json"].get("schema", {}).get("$ref")
            != "#/components/schemas/RunNowRequest"
        ):
            raise SystemExit(f"{name} requires its optional named RunNowRequest JSON body.")
        endpoint = destination / "api" / "default" / f"{name}.py"
        source = endpoint.read_text(encoding="utf-8")
        header = '    headers["Content-Type"] = "application/json"\n'
        json_body = (
            '    if not isinstance(body, Unset):\n        _kwargs["json"] = body.to_dict()\n'
        )
        if (
            source.count(header) != 1
            or source.count(json_body) != 1
            or "body: RunNowRequest | Unset = UNSET" not in source
        ):
            raise SystemExit(f"The pinned optional {name} body template has changed.")
        # The pinned generator sets this header even when its optional body is UNSET.
        endpoint.write_text(
            source.replace(header, "    if not isinstance(body, Unset):\n    " + header),
            encoding="utf-8",
        )
    shutil.copyfile(ROOT / "templates" / "LICENSE.openapi-python-client", destination / "LICENSE")
    subprocess.run(
        [
            sys.executable,
            "-m",
            "ruff",
            "check",
            "--fix",
            "--select",
            "E,F,I,UP",
            "--ignore",
            "E501",
            str(destination),
        ],
        check=True,
        cwd=ROOT,
    )
    format_python(destination)


def format_python(directory: Path) -> None:
    """Format with LF, since the generator's text writes use CRLF on Windows."""
    subprocess.run(
        [
            sys.executable,
            "-m",
            "ruff",
            "format",
            "--config",
            "format.line-ending = 'lf'",
            str(directory),
        ],
        check=True,
        cwd=ROOT,
    )


def files(directory: Path) -> dict[Path, bytes]:
    return {
        path.relative_to(directory): path.read_bytes()
        for path in directory.rglob("*")
        if path.is_file() and "__pycache__" not in path.parts
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(prefix="proofline-sdk-generation-") as temporary:
        generated = Path(temporary) / "generated"
        generate(generated)
        if args.check:
            check_version()
            if files(generated) != files(OUTPUT):
                raise SystemExit("The generated Python API differs; run scripts/generate.py.")
        else:
            if OUTPUT.exists():
                shutil.rmtree(OUTPUT)
            shutil.copytree(generated, OUTPUT)


if __name__ == "__main__":
    main()
