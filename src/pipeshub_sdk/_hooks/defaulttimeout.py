"""
Let operations wait for slow answers instead of httpx's 5 s default.

httpx times every phase out after 5 s, read included, so a chat whose model took longer than
that to start answering failed with ``httpx.ReadTimeout``. The clients ``Pipeshub()`` creates get
their own default (5 s, connect 30 s). An operation sent through one of them, still on that
default, waits for reads as long as the server keeps the connection open; connecting, writing and
waiting for a pooled connection still time out. Requests made outside an operation (the OAuth
token request) keep the finite default. A client the caller passes in, and any ``timeout_ms``,
are left as given.

Decided on the client that sends the request: only the clients ``Pipeshub()`` creates carry the
event hook that lifts the read limit, and only requests that went through the operation hooks are
marked for it.
"""

from typing import Union

import httpx

from pipeshub_sdk.sdkconfiguration import SDKConfiguration

from .types import BeforeRequestContext, BeforeRequestHook, SDKInitHook

CONNECT_TIMEOUT_S = 30.0
CLIENT_TIMEOUT = httpx.Timeout(5.0, connect=CONNECT_TIMEOUT_S)
# Only the read limit is lifted: writing the request and waiting for a pooled connection stay bounded.
DEFAULT_TIMEOUT = httpx.Timeout(5.0, connect=CONNECT_TIMEOUT_S, read=None)
_OPERATION = "pipeshub_operation"


def _lift_read_limit(request: httpx.Request) -> None:
    # A timeout_ms sets every phase alike, so it never equals the client default.
    if request.extensions.pop(_OPERATION, False) and request.extensions.get("timeout") == CLIENT_TIMEOUT.as_dict():
        request.extensions["timeout"] = DEFAULT_TIMEOUT.as_dict()


async def _lift_read_limit_async(request: httpx.Request) -> None:
    _lift_read_limit(request)


class DefaultTimeoutHook(SDKInitHook, BeforeRequestHook):
    def sdk_init(self, config: SDKConfiguration) -> SDKConfiguration:
        if not config.client_supplied and isinstance(config.client, httpx.Client):
            config.client.timeout = CLIENT_TIMEOUT
            config.client.event_hooks["request"].append(_lift_read_limit)
        if not config.async_client_supplied and isinstance(config.async_client, httpx.AsyncClient):
            config.async_client.timeout = CLIENT_TIMEOUT
            config.async_client.event_hooks["request"].append(_lift_read_limit_async)
        return config

    def before_request(
        self, hook_ctx: BeforeRequestContext, request: httpx.Request
    ) -> Union[httpx.Request, Exception]:
        request.extensions[_OPERATION] = True
        return request
