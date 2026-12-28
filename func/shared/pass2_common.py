"""Shared deterministic helpers for the Step06--09 Pass2 boundary."""

from __future__ import annotations

import base64
from copy import deepcopy
from functools import lru_cache
import hashlib
import json
import os
from pathlib import Path
from typing import Any

from func.shared.pipeline_common import file_version
from func.shared.runtime_paths import runtime_path


class Pass2PipelineError(RuntimeError):
    def __init__(self, code: str, message: str) -> None:
        super().__init__(message)
        self.code = code


def load_json_object(path: Path, *, code: str) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise Pass2PipelineError(code, f"Unable to read JSON {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise Pass2PipelineError(code, f"JSON root must be an object: {path}")
    return value


def _validate_local_schema_references(schema: dict[str, Any], *, schema_name: str) -> None:
    """Fail fast when a canonical schema contains a dangling local ``$ref``.

    ``jsonschema.Draft202012Validator.check_schema`` validates the schema
    vocabulary but does not guarantee that every local JSON Pointer resolves.
    Resolve all local references here so a packaging regression is reported at
    schema-load time instead of later during candidate validation.
    """

    def resolve(reference: str) -> None:
        if not reference.startswith("#/"):
            raise Pass2PipelineError(
                "SCHEMA_LOAD_FAILED",
                f"{schema_name} contains unsupported non-local $ref: {reference}",
            )
        target: Any = schema
        for raw_part in reference.removeprefix("#/").split("/"):
            part = raw_part.replace("~1", "/").replace("~0", "~")
            if not isinstance(target, dict) or part not in target:
                raise Pass2PipelineError(
                    "SCHEMA_LOAD_FAILED",
                    f"{schema_name} contains unresolved local $ref: {reference}",
                )
            target = target[part]

    def visit(value: Any) -> None:
        if isinstance(value, dict):
            reference = value.get("$ref")
            if reference is not None:
                if not isinstance(reference, str):
                    raise Pass2PipelineError(
                        "SCHEMA_LOAD_FAILED",
                        f"{schema_name} contains a non-string $ref",
                    )
                resolve(reference)
            for child in value.values():
                visit(child)
        elif isinstance(value, list):
            for child in value:
                visit(child)

    visit(schema)


@lru_cache(maxsize=32)
def _checked_draft2020_schema(schema_text: str) -> None:
    import jsonschema

    jsonschema.Draft202012Validator.check_schema(json.loads(schema_text))


@lru_cache(maxsize=24)
def _schema_revision(path: Path, version: tuple[int, int, int, int, int], name: str) -> dict[str, Any]:
    schema = load_json_object(path, code="SCHEMA_LOAD_FAILED")
    _validate_local_schema_references(schema, schema_name=name)
    try:
        _checked_draft2020_schema(json.dumps(schema, ensure_ascii=False, separators=(",", ":")))
    except ModuleNotFoundError:
        pass
    except Exception as exc:
        raise Pass2PipelineError(
            "SCHEMA_LOAD_FAILED",
            f"{name} is invalid JSON Schema: {type(exc).__name__}: {exc}",
        ) from exc
    return schema


def load_schema(root: Path, name: str) -> dict[str, Any]:
    path = runtime_path(root, "prompts", "schemas", name)
    try:
        version = file_version(path)
    except OSError as exc:
        raise Pass2PipelineError("SCHEMA_LOAD_FAILED", f"Unable to read JSON {path}: {exc}") from exc
    return deepcopy(_schema_revision(path, version, name))


def validate_schema(
    root: Path, name: str, value: dict[str, Any], *, code: str = "SCHEMA_VALIDATION_FAILED",
    loaded_schema: dict[str, Any] | None = None,
) -> None:
    """Validate against the canonical schema already loaded for this request, if supplied."""
    try:
        import jsonschema
        schema = loaded_schema if loaded_schema is not None else load_schema(root, name)
        validator_type = jsonschema.validators.validator_for(schema)
        if validator_type is not jsonschema.Draft202012Validator:
            validator_type.check_schema(schema)
        elif loaded_schema is not None:
            # Request callers normally supply a copy of a previously checked
            # document. Validate changed or independently supplied content too.
            _checked_draft2020_schema(json.dumps(schema, ensure_ascii=False, separators=(",", ":")))
        error = jsonschema.exceptions.best_match(validator_type(schema).iter_errors(value))
        if error is not None:
            raise error
    except Pass2PipelineError:
        raise
    except ModuleNotFoundError as exc:
        raise Pass2PipelineError(code, "jsonschema is required for Pass2 validation.") from exc
    except Exception as exc:
        raise Pass2PipelineError(code, f"{name} validation failed: {exc}") from exc


def write_validated_atomic(root: Path, path: Path, value: dict[str, Any], *, schema_name: str) -> None:
    """Validate then atomically replace one operational JSON output."""
    validate_schema(root, schema_name, value)
    temporary = path.with_name(f".{path.name}.tmp")
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        temporary.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        os.replace(temporary, path)
    except OSError as exc:
        raise Pass2PipelineError("ATOMIC_WRITE_FAILED", f"Unable to write {path}: {exc}") from exc
    finally:
        if temporary.exists():
            try:
                temporary.unlink()
            except OSError:
                pass


def template_text_and_hash(root: Path, name: str) -> tuple[str, str]:
    path = runtime_path(root, "prompts", "templates", name)
    try:
        raw = path.read_bytes()
        # Match read_text's universal-newline behavior while hashing the original bytes.
        return raw.decode("utf-8").replace("\r\n", "\n").replace("\r", "\n"), hashlib.sha256(raw).hexdigest()
    except OSError as exc:
        raise Pass2PipelineError("PROMPT_MISSING", f"Pass2 prompt is missing: {path}") from exc


def image_data_url(path: Path, *, expected_sha256: str | None = None) -> str:
    try:
        content = path.read_bytes()
    except OSError as exc:
        raise Pass2PipelineError("PNG_MISSING", f"Unable to read evidence PNG: {path}") from exc
    if isinstance(expected_sha256, str) and expected_sha256:
        if hashlib.sha256(content).hexdigest() != expected_sha256.lower():
            raise Pass2PipelineError("PNG_HASH_MISMATCH", f"Evidence PNG does not match its Step06 hash: {path}")
    return "data:image/png;base64," + base64.b64encode(content).decode("ascii")


def active_candidate_groups(package: dict[str, Any], candidate_id: str | None = None) -> list[dict[str, Any]]:
    groups = package.get("candidates")
    if not isinstance(groups, list):
        raise Pass2PipelineError("STEP06_PACKAGE_INVALID", "Step06 package has no candidates list.")
    selected = [item for item in groups if isinstance(item, dict) and (candidate_id is None or item.get("candidate_id") == candidate_id)]
    if candidate_id is not None and not selected:
        raise Pass2PipelineError("CANDIDATE_ID_MISSING", f"Candidate is not in Step06 package: {candidate_id}")
    return selected
