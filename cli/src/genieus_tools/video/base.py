"""Video generator abstract base class."""

from __future__ import annotations

from abc import ABC, abstractmethod

from genieus_tools.common.models import GenerationResult, VideoConfig


class VideoGenerator(ABC):
    """Abstract base for video generation providers."""

    provider: str
    model: str

    def __init__(self, model: str):
        self.model = model

    @abstractmethod
    async def generate(self, config: VideoConfig) -> GenerationResult:
        """Generate a video. Blocks until complete or times out."""
        ...
