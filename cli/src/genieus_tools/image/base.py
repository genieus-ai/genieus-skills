"""Image generator abstract base class."""

from __future__ import annotations

from abc import ABC, abstractmethod

from genieus_tools.common.models import GenerationResult, ImageConfig


class ImageGenerator(ABC):
    """Abstract base for image generation providers."""

    provider: str
    model: str

    def __init__(self, model: str):
        self.model = model

    @abstractmethod
    async def generate(self, config: ImageConfig) -> GenerationResult:
        """Generate image(s). Returns result with output file paths."""
        ...
