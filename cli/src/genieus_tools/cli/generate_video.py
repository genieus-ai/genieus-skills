"""CLI entry point for generate-video command."""

from __future__ import annotations

import asyncio
import json
import sys

import click

from genieus_tools.common.models import VideoConfig
from genieus_tools.common.output import error_result, success_result
from genieus_tools.video.factory import get_video_generator


@click.command()
@click.option("--provider", required=True, help="Provider name (google, wavespeed)")
@click.option("--model", required=True, help="Model identifier")
@click.option("--prompt", required=True, help="Generation prompt")
@click.option("--output", required=True, type=click.Path(), help="Output file path")
@click.option("--image", type=click.Path(exists=True), default=None, help="Starting frame for image-to-video")
@click.option("--aspect-ratio", default="9:16", help="Aspect ratio (default: 9:16)")
@click.option("--negative-prompt", default=None, help="Negative prompt")
@click.option("--person-generation", default=None, help="Person generation setting")
@click.option("--duration", type=int, default=None, help="Duration in seconds")
def main(
    provider: str,
    model: str,
    prompt: str,
    output: str,
    image: str | None,
    aspect_ratio: str,
    negative_prompt: str | None,
    person_generation: str | None,
    duration: int | None,
):
    """Generate a video using the specified provider and model."""
    try:
        generator = get_video_generator(provider, model)
    except ValueError as e:
        click.echo(json.dumps(error_result(provider, model, "generation_failed", str(e), 0.0)))
        sys.exit(2)

    config = VideoConfig(
        prompt=prompt,
        output=output,
        image=image,
        aspect_ratio=aspect_ratio,
        negative_prompt=negative_prompt,
        person_generation=person_generation,
        duration=duration,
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
            metadata=result.metadata,
        )))
        sys.exit(1 if result.error_code != "connection_error" else 3)


if __name__ == "__main__":
    main()
