"""JSON output formatting for CLI tools.

All CLI output goes to stdout as JSON. Progress goes to stderr.
"""

from __future__ import annotations

VALID_ERROR_CODES = frozenset({
    "generation_failed",
    "download_failed",
    "content_policy",
    "timeout",
    "quota_exceeded",
    "invalid_image",
    "connection_error",
    "unknown",
})


def success_result(
    provider: str,
    model: str,
    output_files: list[str],
    elapsed_seconds: float,
    metadata: dict | None = None,
) -> dict:
    """Build a success JSON result."""
    return {
        "status": "success",
        "provider": provider,
        "model": model,
        "output_files": output_files,
        "elapsed_seconds": round(elapsed_seconds, 1),
        "metadata": metadata or {},
    }


def error_result(
    provider: str,
    model: str,
    error_code: str,
    error_message: str,
    elapsed_seconds: float,
    metadata: dict | None = None,
) -> dict:
    """Build an error JSON result."""
    if error_code not in VALID_ERROR_CODES:
        error_code = "unknown"
    result = {
        "status": "error",
        "provider": provider,
        "model": model,
        "error_code": error_code,
        "error_message": error_message,
        "elapsed_seconds": round(elapsed_seconds, 1),
    }
    if metadata:
        result["metadata"] = metadata
    return result
