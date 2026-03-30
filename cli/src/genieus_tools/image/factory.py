"""Image generator factory — routes provider:model to concrete generators."""

from __future__ import annotations

from genieus_tools.image.base import ImageGenerator
from genieus_tools.image.gemini import GeminiImageGenerator

_PROVIDERS: dict[str, type[ImageGenerator]] = {
    "google": GeminiImageGenerator,
}


def get_image_generator(provider: str, model: str) -> ImageGenerator:
    """Create an image generator for the given provider and model."""
    cls = _PROVIDERS.get(provider)
    if cls is None:
        raise ValueError(
            f"Unknown image provider: {provider!r}. "
            f"Available: {sorted(_PROVIDERS)}"
        )
    return cls(model=model)
