"""Module for building urls."""

from collections.abc import Iterable
from urllib.parse import quote_plus


def join_url(endpoint: str, params: Iterable[str]) -> str:
    """Append the URL-encoded params to the endpoint as path segments."""
    return "/".join([endpoint.rstrip("/"), *map(quote_plus, params)])
