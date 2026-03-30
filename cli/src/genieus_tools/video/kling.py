"""KlingGenerator — Kling video generation via WaveSpeed API."""

from __future__ import annotations

import asyncio
import base64
import sys
import time
from pathlib import Path

import httpx

from genieus_tools.common.models import GenerationResult, VideoConfig
from genieus_tools.common.proxy import get_api_config
from genieus_tools.video.base import VideoGenerator

MAX_POLL_SECONDS = 360  # 6 minutes
POLL_INTERVAL = 10

_DEFAULT_NEGATIVE_PROMPT = (
    "text, captions, subtitles, watermark, titles, letters, words, credits, logo, "
    "fish-eye, barrel distortion, wide-angle distortion, lens distortion, "
    "black edges, vignette, letterbox"
)

_ENDPOINT_MAP = {
    "kling-v3.0-pro": "kwaivgi/kling-v3.0-pro",
    "kling-v3.0-std": "kwaivgi/kling-v3.0-std",
    "kling-v3.0-standard": "kwaivgi/kling-v3.0-std",  # alias
}


def _create_http_client() -> httpx.AsyncClient:
    return httpx.AsyncClient(
        timeout=httpx.Timeout(connect=10.0, read=300.0, write=10.0, pool=10.0),
        follow_redirects=True,  # WaveSpeed CDN may return 302 → signed URL
    )


class KlingGenerator(VideoGenerator):
    """Kling video generator via WaveSpeed API."""

    provider = "wavespeed"

    async def generate(self, config: VideoConfig) -> GenerationResult:
        start = time.time()
        base_url, auth_headers = get_api_config("wavespeed")
        client = _create_http_client()

        try:
            api_model = _ENDPOINT_MAP.get(self.model, self.model)
            mode = "image-to-video" if config.image else "text-to-video"
            endpoint = f"{api_model}/{mode}"

            duration = config.duration or 5
            if not (3 <= duration <= 15):
                return GenerationResult(
                    status="error",
                    error_code="invalid_duration",
                    error_message=f"Duration must be 3-15 seconds, got {duration}",
                    elapsed_seconds=0.0,
                )

            body: dict = {
                "prompt": config.prompt,
                "duration": duration,
                "sound": True,  # always generate with audio
                "negative_prompt": config.negative_prompt or _DEFAULT_NEGATIVE_PROMPT,
            }

            if config.image:
                # I2V mode: only prompt, image, duration, sound accepted
                image_data = Path(config.image).read_bytes()
                body["image"] = base64.b64encode(image_data).decode()
            else:
                # T2V mode: also supports aspect_ratio, cfg_scale
                body["aspect_ratio"] = config.aspect_ratio or "9:16"
                body["cfg_scale"] = 0.5

            headers = {**auth_headers, "Content-Type": "application/json"}
            resp = await client.post(
                f"{base_url}/api/v3/{endpoint}",
                json=body,
                headers=headers,
            )
            resp.raise_for_status()
            # WaveSpeed returns {"data": {"id": "pred_..."}} on submit
            task_id = resp.json()["data"]["id"]

            print("Polling for completion...", file=sys.stderr)
            while True:
                elapsed = time.time() - start
                if elapsed > MAX_POLL_SECONDS:
                    return GenerationResult(
                        status="error",
                        error_code="timeout",
                        error_message=f"Generation timed out after {MAX_POLL_SECONDS}s",
                        elapsed_seconds=elapsed,
                    )

                poll_resp = await client.get(
                    f"{base_url}/api/v3/predictions/{task_id}/result",
                    headers=auth_headers,
                )
                poll_data = poll_resp.json()["data"]

                # WaveSpeed uses "status" and "outputs" (flat URL array)
                if poll_data["status"] == "completed":
                    outputs = poll_data.get("outputs", [])
                    if not outputs:
                        return GenerationResult(
                            status="error",
                            error_code="generation_failed",
                            error_message="Completed but no output URLs returned",
                            elapsed_seconds=time.time() - start,
                        )
                    video_url = outputs[0]
                    break
                elif poll_data["status"] == "failed":
                    error_msg = poll_data.get("error") or "WaveSpeed generation failed"
                    return GenerationResult(
                        status="error",
                        error_code="generation_failed",
                        error_message=error_msg,
                        elapsed_seconds=time.time() - start,
                    )

                print(f"  {elapsed:.0f}s elapsed...", file=sys.stderr)
                await asyncio.sleep(POLL_INTERVAL)

            output_path = Path(config.output)
            output_path.parent.mkdir(parents=True, exist_ok=True)

            dl_resp = await client.get(video_url)
            output_path.write_bytes(dl_resp.content)

            elapsed = time.time() - start
            return GenerationResult(
                status="success",
                output_files=[str(output_path)],
                elapsed_seconds=elapsed,
                metadata={"aspect_ratio": config.aspect_ratio, "mode": mode},
            )

        except (httpx.ConnectError, ConnectionError) as e:
            return GenerationResult(
                status="error",
                error_code="connection_error",
                error_message=str(e),
                elapsed_seconds=time.time() - start,
            )
        except httpx.HTTPStatusError as e:
            return GenerationResult(
                status="error",
                error_code="generation_failed",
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
        finally:
            await client.aclose()


