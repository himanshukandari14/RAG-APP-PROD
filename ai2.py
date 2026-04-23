"""
ai2.py
~~~~~~~~
Provides a simple factory for creating an Anthropic client using the
`anthropic` Python SDK. The client is configured from environment variables
or a settings object if one is available in the project.
"""

from __future__ import annotations

import os
import logging
from typing import Optional

try:
    # The Anthropic SDK is optional; import lazily so the module can be
    # imported even if the dependency is not installed (useful for CI).
    from anthropic import Anthropic, APIError  # type: ignore
except Exception as exc:  # pragma: no cover
    raise ImportError(
        "Anthropic SDK is required for ai2 module. Install with `pip install anthropic`."
    ) from exc

logger = logging.getLogger(__name__)


def _get_api_key() -> Optional[str]:
    """
    Retrieve the Anthropic API key from environment variables.
    Returns ``None`` if not set.
    """
    return os.getenv("ANTHROPIC_API_KEY")


def get_anthropic_client() -> Anthropic:
    """
    Instantiate and return an Anthropic client.

    Raises:
        RuntimeError: If the ``ANTHROPIC_API_KEY`` environment variable is missing.
    """
    api_key = _get_api_key()
    if not api_key:
        raise RuntimeError(
            "Anthropic API key not found. Set the ANTHROPIC_API_KEY environment variable."
        )

    try:
        client = Anthropic(api_key=api_key)
        logger.debug("Anthropic client created successfully.")
        return client
    except APIError as e:  # pragma: no cover
        logger.error("Failed to create Anthropic client: %s", e)
        raise

__all__ = ["get_anthropic_client"]
