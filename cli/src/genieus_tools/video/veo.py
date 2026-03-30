"""VeoGenerator — Google Veo video generation."""

from __future__ import annotations

import asyncio
import sys
import time
from pathlib import Path

from google import genai
from google.genai import types

from genieus_tools.common.models import GenerationResult, VideoConfig
from genieus_tools.common.proxy import get_api_config
from genieus_tools.video.base import VideoGenerator

MAX_POLL_SECONDS = 360  # 6 minutes
POLL_INTERVAL = 10


def _create_client() -> genai.Client:
    """Create a google-genai client for video generation."""
    base_url, auth = get_api_config("google")
    api_key = auth.get("api_key") or auth.get("x-goog-api-key", "")
    return genai.Client(
        api_key=api_key,
        http_options={"api_version": "v1beta", "base_url": base_url},
    )


class VeoGenerator(VideoGenerator):
    """Google Veo video generator (text-to-video and image-to-video)."""

    provider = "google"

    async def generate(self, config: VideoConfig) -> GenerationResult:
        start = time.time()
        client = _create_client()

        try:
            kwargs: dict = {
                "model": self.model,
                "prompt": config.prompt,
                "config": types.GenerateVideosConfig(
                    aspect_ratio=config.aspect_ratio,
                    **({"person_generation": config.person_generation} if config.person_generation else {}),
                    **({"negative_prompt": config.negative_prompt} if config.negative_prompt else {}),
                    **({"duration_seconds": config.duration} if config.duration else {}),
                ),
            }

            if config.image:
                kwargs["image"] = types.Image.from_file(location=config.image)

            operation = client.models.generate_videos(**kwargs)

            print("Polling for completion...", file=sys.stderr)
            while not operation.done:
                elapsed = time.time() - start
                if elapsed > MAX_POLL_SECONDS:
                    return GenerationResult(
                        status="error",
                        error_code="timeout",
                        error_message=f"Generation timed out after {MAX_POLL_SECONDS}s",
                        elapsed_seconds=elapsed,
                    )
                await asyncio.sleep(POLL_INTERVAL)
                operation = client.operations.get(operation)
                print(f"  {elapsed:.0f}s elapsed...", file=sys.stderr)

            output_path = Path(config.output)
            output_path.parent.mkdir(parents=True, exist_ok=True)

            # SDK's files.download() uses _build_request which respects base_url,
            # so the download request goes through the proxy correctly.
            # The proxy must return binary responses as Response (not JSONResponse).
            video = operation.response.generated_videos[0]
            file_name = getattr(video.video, "name", None)

            try:
                print("  Downloading video...", file=sys.stderr)
                client.files.download(file=video.video)
                video.video.save(str(output_path))
            except Exception as dl_err:
                # Generation succeeded but download failed — include file_name
                # so the caller can retry with `download-video --file <name>`.
                return GenerationResult(
                    status="error",
                    error_code="download_failed",
                    error_message=str(dl_err),
                    elapsed_seconds=time.time() - start,
                    metadata={"file_name": file_name},
                )

            elapsed = time.time() - start
            mode = "image-to-video" if config.image else "text-to-video"

            return GenerationResult(
                status="success",
                output_files=[str(output_path)],
                elapsed_seconds=elapsed,
                metadata={"aspect_ratio": config.aspect_ratio, "mode": mode},
            )

        except ConnectionError as e:
            return GenerationResult(
                status="error",
                error_code="connection_error",
                error_message=str(e),
                elapsed_seconds=time.time() - start,
            )
        except Exception as e:
            error_msg = str(e)
            error_code = "generation_failed"
            if "policy" in error_msg.lower():
                error_code = "content_policy"
            elif "quota" in error_msg.lower() or "rate" in error_msg.lower():
                error_code = "quota_exceeded"

            return GenerationResult(
                status="error",
                error_code=error_code,
                error_message=error_msg,
                elapsed_seconds=time.time() - start,
            )
