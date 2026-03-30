"""CLI entry point for generate-image command."""

from __future__ import annotations

import asyncio
import json
import sys

import click

from genieus_tools.common.models import ImageConfig
from genieus_tools.common.output import error_result, success_result
from genieus_tools.image.factory import get_image_generator


@click.command()
@click.option("--provider", required=True, help="Provider name (google)")
@click.option("--model", required=True, help="Model identifier")
@click.option("--prompt", required=True, help="Generation prompt")
@click.option("--output", required=True, type=click.Path(), help="Output file path")
@click.option("--aspect-ratio", default="9:16", help="Aspect ratio (default: 9:16)")
@click.option("--references", multiple=True, help="Reference image paths (repeat flag for each file)")
@click.option("--variants", type=int, default=1, help="Number of variants to generate (default: 1)")
@click.option("--image-size", default=None, help="Image resolution (e.g., 2K)")
def main(
    provider: str,
    model: str,
    prompt: str,
    output: str,
    aspect_ratio: str,
    references: tuple[str, ...],
    variants: int,
    image_size: str | None,
):
    """Generate an image using the specified provider and model."""
    try:
        generator = get_image_generator(provider, model)
    except ValueError as e:
        click.echo(json.dumps(error_result(provider, model, "generation_failed", str(e), 0.0)))
        sys.exit(2)

    config = ImageConfig(
        prompt=prompt,
        output=output,
        aspect_ratio=aspect_ratio,
        references=list(references) if references else None,
        variants=variants,
        image_size=image_size,
    )

    result = asyncio.run(generator.generate(config))

    if result.status == "success":
        click.echo(json.dumps(success_result(
            provider=provider,
            model=model,
            output_files=result.output_files,
            elapsed_seconds=result.elapsed_seconds,
            metadata=result.metadata,
        )))
        sys.exit(0)
    else:
        click.echo(json.dumps(error_result(
            provider=provider,
            model=model,
            error_code=result.error_code or "unknown",
            error_message=result.error_message or "Unknown error",
            elapsed_seconds=result.elapsed_seconds,
        )))
        sys.exit(1 if result.error_code != "connection_error" else 3)


if __name__ == "__main__":
    main()
