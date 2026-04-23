import os
from typing import Optional

try:
    import openai
except ImportError as e:
    raise ImportError(
        "The 'openai' package is required for AI functionality. "
        "Install it with `pip install openai`."
    ) from e


def setup_openai(
    api_key: Optional[str] = None,
    base_url: Optional[str] = None,
    timeout: int = 30,
) -> None:
    """
    Configure the global OpenAI client.

    Parameters
    ----------
    api_key: optional API key; falls back to ``OPENAI_API_KEY`` env var.
    base_url: optional custom endpoint (Azure, proxy, etc.).
    timeout: HTTP timeout in seconds.
    """
    key = api_key or os.getenv("OPENAI_API_KEY")
    if not key:
        raise RuntimeError(
            "OpenAI API key not found. Set OPENAI_API_KEY or pass it to setup_openai()."
        )
    openai.api_key = key
    if base_url:
        openai.base_url = base_url
    openai.timeout = timeout
    # Ensure the client uses the provided configuration globally
    # No return value; configuration is applied to the openai module directly.
