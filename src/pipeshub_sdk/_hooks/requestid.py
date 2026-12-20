"""
Stamp an x-request-id trace header onto every outbound SDK request, and give
every HTTP error the id to quote when reporting it.
"""

import uuid
from typing import Optional

import httpx

from ..errors.pipeshuberror import PipeshubError
from .types import BeforeRequestContext, BeforeRequestHook

REQUEST_ID_HEADER = "x-request-id"


class RequestIDHook(BeforeRequestHook):
    def before_request(
        self, hook_ctx: BeforeRequestContext, request: httpx.Request
    ) -> httpx.Request:
        if request.headers.get(REQUEST_ID_HEADER):
            return request
        # No user id in it: PipesHub writes this id on every log line.
        request.headers[REQUEST_ID_HEADER] = f"sdk-py-{uuid.uuid4().hex}"
        return request


def _request_id(error: PipeshubError) -> Optional[str]:
    """The id PipesHub answered with, else the one the request was sent with."""
    return error.headers.get(REQUEST_ID_HEADER) or error.raw_response.request.headers.get(
        REQUEST_ID_HEADER
    )


# PipeshubError is generated; the property is attached here so regeneration keeps it.
PipeshubError.request_id = property(_request_id)  # type: ignore[attr-defined]
