"""Shared data models for sandbox generation tools."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class VideoConfig:
    """Configuration for video generation."""

    prompt: str
    output: str
    aspect_ratio: str = "9:16"
    image: str | None = None
    negative_prompt: str | None = None
    person_generation: str | None = None
    duration: int | None = None


@dataclass
class ImageConfig:
    """Configuration for image generation."""

    prompt: str
    output: str
    aspect_ratio: str = "9:16"
    references: list[str] | None = None
    variants: int = 1
    image_size: str | None = None


@dataclass
class GenerationResult:
    """Result from a generation operation."""

    status: str  # "success" or "error"
    output_files: list[str] = field(default_factory=list)
    elapsed_seconds: float = 0.0
    metadata: dict = field(default_factory=dict)
    error_code: str | None = None
    error_message: str | None = None
