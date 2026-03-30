"""CLI entry point for download-video command.

Retries downloading a previously generated Veo video by file name.
Use when generate-video succeeded but the download step failed.
"""

from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import click

from genieus_tools.common.output import error_result, success_result
from genieus_tools.video.veo import _create_client


@click.command()
@click.option("--file", "file_name", required=True, help="File name from error metadata (e.g. files/abc123)")
@click.option("--output", required=True, type=click.Path(), help="Output file path")
def main(file_name: str, output: str):
    """Download a previously generated Veo video by file name."""
    start = time.time()
    provider = "google"
    model = "veo"

    try:
        client = _create_client()
        output_path = Path(output)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        print(f"Downloading {file_name}...", file=sys.stderr)
        data = client.files.download(file=file_name)
        output_path.write_bytes(data)
        print(f"Saved to {output}", file=sys.stderr)

        click.echo(json.dumps(success_result(
            provider=provider,
            model=model,
            output_files=[str(output_path)],
            elapsed_seconds=time.time() - start,
        )))
        sys.exit(0)

    except ConnectionError as e:
        click.echo(json.dumps(error_result(
            provider=provider, model=model,
            error_code="connection_error",
            error_message=str(e),
            elapsed_seconds=time.time() - start,
        )))
        sys.exit(3)

    except Exception as e:
        click.echo(json.dumps(error_result(
            provider=provider, model=model,
            error_code="download_failed",
            error_message=str(e),
            elapsed_seconds=time.time() - start,
            metadata={"file_name": file_name},
        )))
        sys.exit(1)


if __name__ == "__main__":
    main()
