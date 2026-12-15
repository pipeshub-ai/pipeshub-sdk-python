"""Operations sent through the clients Pipeshub() creates wait for slow answers. The OAuth token request,
timeout_ms and a client the caller passes in keep their timeouts, whichever client carries the request."""

import asyncio
import itertools

import httpx
import pytest

from pipeshub_sdk import Pipeshub, models
from pipeshub_sdk._hooks import versioncheck
from pipeshub_sdk._hooks.defaulttimeout import CLIENT_TIMEOUT, DEFAULT_TIMEOUT

API = "https://pipeshub.example/api/v1"
TOKEN = "/api/v1/oauth2/token"
_CLIENT_IDS = itertools.count()  # a token is cached per credentials: each client here fetches its own

_PROXY_VARS = ("HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY", "http_proxy", "https_proxy", "all_proxy")


@pytest.fixture(autouse=True)
def _no_proxy_from_env(monkeypatch):
    # httpx mounts a proxy transport from these variables, and it would take requests ahead of the mock one.
    for name in _PROXY_VARS:
        monkeypatch.delenv(name, raising=False)


def _handler(seen: dict):
    def handle(request: httpx.Request) -> httpx.Response:
        seen.setdefault(request.url.path, []).append(request.extensions["timeout"])
        if request.url.path == TOKEN:
            return httpx.Response(200, json={"access_token": "t", "token_type": "Bearer", "expires_in": 3600})
        return httpx.Response(200, json={})

    return handle


def _pipeshub(seen: dict, client=None, async_client=None) -> Pipeshub:
    """A Pipeshub whose own clients (those not passed in) send to a mock transport."""
    transport = httpx.MockTransport(_handler(seen))
    ph = Pipeshub(
        server_url=API,
        security=models.Security(
            oauth2=models.SchemeOauth2(client_id=f"id-{next(_CLIENT_IDS)}", client_secret="secret", token_url=f"https://pipeshub.example{TOKEN}")
        ),
        **({"client": client} if client is not None else {}),
        **({"async_client": async_client} if async_client is not None else {}),
    )
    config = ph.sdk_configuration
    # pylint: disable=protected-access
    if client is None:
        config.client._transport = transport
    if async_client is None:
        config.async_client._transport = transport
    return ph


def _operation(seen: dict) -> list:
    return [t for path, ts in seen.items() if path != TOKEN for t in ts]


def _call(ph: Pipeshub, use_async: bool = False, **call) -> None:
    try:
        if use_async:
            asyncio.run(ph.organizations.get_current_organization_async(**call))
        else:
            ph.organizations.get_current_organization(**call)
    except Exception:  # noqa: BLE001 - only the requests matter here, not how `{}` validates
        pass


def _skip_version_check(monkeypatch):
    monkeypatch.setattr(versioncheck, "_checked", {API, "https://pipeshub.example"})


def test_an_operation_waits_for_reads_but_the_token_request_does_not(monkeypatch):
    _skip_version_check(monkeypatch)
    for use_async in (False, True):
        seen: dict = {}
        _call(_pipeshub(seen), use_async)
        assert seen[TOKEN] == [CLIENT_TIMEOUT.as_dict()]
        assert _operation(seen) == [DEFAULT_TIMEOUT.as_dict()]
        assert DEFAULT_TIMEOUT.as_dict() == {"connect": 30.0, "read": None, "write": 5.0, "pool": 5.0}


def test_timeout_ms_is_kept_even_when_it_equals_httpx_default(monkeypatch):
    _skip_version_check(monkeypatch)
    for ms in (1000, 5000):
        seen: dict = {}
        _call(_pipeshub(seen), timeout_ms=ms)
        assert _operation(seen) == [httpx.Timeout(ms / 1000).as_dict()]


def test_a_supplied_client_keeps_its_timeout_whatever_its_value(monkeypatch):
    _skip_version_check(monkeypatch)
    for timeout in (httpx.Timeout(5.0), httpx.Timeout(7.0), CLIENT_TIMEOUT):
        seen: dict = {}
        mine = httpx.Client(transport=httpx.MockTransport(_handler(seen)), timeout=timeout)
        _call(_pipeshub(seen, client=mine))
        assert _operation(seen) == [timeout.as_dict()]


def test_mixed_clients_each_keep_their_own_rule(monkeypatch):
    _skip_version_check(monkeypatch)
    # A supplied sync client with the client default's value; the async client is Pipeshub's own.
    seen: dict = {}
    mine = httpx.Client(transport=httpx.MockTransport(_handler(seen)), timeout=CLIENT_TIMEOUT)
    ph = _pipeshub(seen, client=mine)
    _call(ph)
    assert _operation(seen) == [CLIENT_TIMEOUT.as_dict()]
    seen.clear()
    _call(ph, use_async=True)
    assert _operation(seen) == [DEFAULT_TIMEOUT.as_dict()]

    # The reverse: a supplied async client with that value; the sync client is Pipeshub's own.
    seen = {}
    mine_async = httpx.AsyncClient(transport=httpx.MockTransport(_handler(seen)), timeout=CLIENT_TIMEOUT)
    ph = _pipeshub(seen, async_client=mine_async)
    _call(ph, use_async=True)
    assert _operation(seen) == [CLIENT_TIMEOUT.as_dict()]
    seen.clear()
    _call(ph)
    assert _operation(seen) == [DEFAULT_TIMEOUT.as_dict()]


def test_the_clients_pipeshub_creates_get_the_client_default():
    ph = Pipeshub()
    for client in (ph.sdk_configuration.client, ph.sdk_configuration.async_client):
        assert client.timeout == CLIENT_TIMEOUT
