"""API configuration for Genieus Creative Tools.

Supports two modes:
1. Direct API: Set GOOGLE_API_KEY and/or WAVESPEED_API_KEY environment variables
2. Proxy mode (internal): Set GENAI_PROXY_URL, WAVESPEED_PROXY_URL, MODAL_SANDBOX_ID

Direct API mode is tried first. If direct API keys are not found, falls back to
proxy mode for backward compatibility with internal sandbox environments.
"""

from __future__ import annotations

import os

# Default API base URLs for direct mode
_DIRECT_CONFIG = {
    "google": {
        "env_var": "GOOGLE_API_KEY",
        "base_url": "https://generativelanguage.googleapis.com",
    },
    "wavespeed": {
        "env_var": "WAVESPEED_API_KEY",
        "base_url": "https://api.wavespeed.ai",
    },
}

# Legacy proxy configuration for internal sandbox environments
_PROXY_CONFIG = {
    "google": {
        "env_var": "GENAI_PROXY_URL",
        "header_key": "x-goog-api-key",
    },
    "wavespeed": {
        "env_var": "WAVESPEED_PROXY_URL",
        "header_key": "x-sandbox-id",
    },
}


def get_api_config(provider: str) -> tuple[str, dict[str, str]]:
    """Return (base_url, auth_headers) for a given provider.

    Tries direct API keys first, then falls back to proxy configuration.
    Raises RuntimeError if neither direct API key nor proxy config is available.
    Raises ValueError if provider is unknown.
    """
    if provider not in _DIRECT_CONFIG:
        raise ValueError(f"Unknown provider: {provider!r}. Valid: {sorted(_DIRECT_CONFIG)}")

    # Try direct API key first
    direct = _DIRECT_CONFIG[provider]
    api_key = os.environ.get(direct["env_var"])
    if api_key:
        if provider == "google":
            return direct["base_url"], {"api_key": api_key}
        elif provider == "wavespeed":
            return direct["base_url"], {"Authorization": f"Bearer {api_key}"}

    # Fall back to proxy mode
    return _get_proxy_config(provider)


def _get_proxy_config(provider: str) -> tuple[str, dict[str, str]]:
    """Return (base_url, auth_headers) using legacy proxy configuration.

    Reads MODAL_SANDBOX_ID and the provider-specific proxy URL from env.
    Raises RuntimeError if env vars are missing.
    """
    sandbox_id = os.environ.get("MODAL_SANDBOX_ID")
    if not sandbox_id:
        cfg = _DIRECT_CONFIG[provider]
        raise RuntimeError(
            f"No API key found. Set {cfg['env_var']} for direct API access, "
            f"or set MODAL_SANDBOX_ID + {_PROXY_CONFIG[provider]['env_var']} for proxy mode."
        )

    cfg = _PROXY_CONFIG[provider]
    proxy_url = os.environ.get(cfg["env_var"])
    if not proxy_url:
        raise RuntimeError(f"{cfg['env_var']} environment variable is required for proxy mode")

    return proxy_url, {cfg["header_key"]: sandbox_id}
