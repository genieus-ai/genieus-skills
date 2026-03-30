"""Video generator factory — routes provider:model to concrete generators."""

from __future__ import annotations

from genieus_tools.video.base import VideoGenerator
from genieus_tools.video.kling import KlingGenerator
from genieus_tools.video.veo import VeoGenerator

_PROVIDERS: dict[str, type[VideoGenerator]] = {
    "google": VeoGenerator,
    "wavespeed": KlingGenerator,
}


def get_video_generator(provider: str, model: str) -> VideoGenerator:
    """Create a video generator for the given provider and model."""
    cls = _PROVIDERS.get(provider)
    if cls is None:
        raise ValueError(
            f"Unknown video provider: {provider!r}. "
            f"Available: {sorted(_PROVIDERS)}"
        )
    return cls(model=model)
