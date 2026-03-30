"""GeminiImageGenerator — Google Imagen image generation."""

from __future__ import annotations

import asyncio
import sys
import time
from pathlib import Path

from google import genai
from google.genai import types
from PIL import Image

from genieus_tools.common.models import GenerationResult, ImageConfig
from genieus_tools.common.proxy import get_api_config
from genieus_tools.image.base import ImageGenerator

def _create_client() -> genai.Client:
    """Create a google-genai client for image generation."""
    base_url, auth = get_api_config("google")
    api_key = auth.get("api_key") or auth.get("x-goog-api-key", "")
    return genai.Client(
        api_key=api_key,
        http_options={"api_version": "v1beta", "base_url": base_url},
    )


class GeminiImageGenerator(ImageGenerator):
    """Google Gemini image generator (Imagen / Nano Banana)."""

    provider = "google"

    async def generate(self, config: ImageConfig) -> GenerationResult:
        start = time.time()
        client = _create_client()

        try:
            # Build content parts: prompt + reference images
            contents: list = [config.prompt]
            if config.references:
                for ref_path in config.references:
                    contents.append(Image.open(ref_path))

            gen_config = types.GenerateContentConfig(
                response_modalities=["IMAGE"],
                image_config=types.ImageConfig(
                    aspect_ratio=config.aspect_ratio,
                    **({"image_size": config.image_size} if config.image_size else {}),
                ),
            )

            # Generate variants concurrently
            output_files = []
            if config.variants > 1:
                tasks = [
                    self._generate_one(client, contents, gen_config, config, i)
                    for i in range(1, config.variants + 1)
                ]
                results = await asyncio.gather(*tasks, return_exceptions=True)

                for i, res in enumerate(results, 1):
                    if isinstance(res, Exception):
                        print(f"  Variant {i} failed: {res}", file=sys.stderr)
                    elif res:
                        output_files.append(res)
            else:
                path = await self._generate_one(client, contents, gen_config, config, 0)
                if path:
                    output_files.append(path)

            if not output_files:
                return GenerationResult(
                    status="error",
                    error_code="generation_failed",
                    error_message="No images generated successfully",
                    elapsed_seconds=time.time() - start,
                )

            return GenerationResult(
                status="success",
                output_files=output_files,
                elapsed_seconds=time.time() - start,
                metadata={"aspect_ratio": config.aspect_ratio, "variants": len(output_files)},
            )

        except ConnectionError as e:
            return GenerationResult(
                status="error",
                error_code="connection_error",
                error_message=str(e),
                elapsed_seconds=time.time() - start,
            )
        except Exception as e:
            return GenerationResult(
                status="error",
                error_code="generation_failed",
                error_message=str(e),
                elapsed_seconds=time.time() - start,
            )

    async def _generate_one(
        self,
        client: genai.Client,
        contents: list,
        gen_config: types.GenerateContentConfig,
        config: ImageConfig,
        variant_id: int,
    ) -> str | None:
        """Generate a single image variant. Returns output path or None."""
        response = await client.aio.models.generate_content(
            model=self.model,
            contents=contents,
            config=gen_config,
        )

        for part in response.parts or []:
            image = part.as_image()
            if image:
                output_path = self._variant_path(config.output, variant_id, config.variants)
                Path(output_path).parent.mkdir(parents=True, exist_ok=True)
                image.save(output_path)
                print(f"  Variant {variant_id} saved: {output_path}", file=sys.stderr)
                return output_path

        return None

    @staticmethod
    def _variant_path(base_output: str, variant_id: int, total: int) -> str:
        """Generate variant-specific output path."""
        if total <= 1:
            return base_output
        p = Path(base_output)
        return str(p.parent / f"{p.stem}_{variant_id}{p.suffix}")
