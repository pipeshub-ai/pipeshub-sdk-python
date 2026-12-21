"""The request id the SDK sends, and the one an HTTP error gives back to quote."""

import base64
import json
import re

import httpx

from pipeshub_sdk._hooks.requestid import RequestIDHook
from pipeshub_sdk.errors import PipeshubError


def _jwt(claims: dict) -> str:
    payload = base64.urlsafe_b64encode(json.dumps(claims).encode()).rstrip(b"=").decode()
    return f"x.{payload}.y"


def test_an_sdk_py_id_with_no_user_id_in_it():
    request = httpx.Request(
        "GET", "https://pipeshub.example/api", headers={"authorization": f"Bearer {_jwt({'userId': 'u-secret'})}"}
    )
    sent = RequestIDHook().before_request(None, request).headers["x-request-id"]
    assert re.fullmatch(r"sdk-py-[0-9a-f]{32}", sent)
    assert "u-secret" not in sent


def test_an_id_the_request_already_carries_is_kept():
    request = httpx.Request("GET", "https://pipeshub.example/api", headers={"x-request-id": "web-outer"})
    assert RequestIDHook().before_request(None, request).headers["x-request-id"] == "web-outer"


def test_an_error_has_the_id_to_quote():
    request = httpx.Request("GET", "https://pipeshub.example/api", headers={"x-request-id": "sdk-py-sent"})
    answered = httpx.Response(500, headers={"x-request-id": "sdk-py-answered"}, request=request)
    assert PipeshubError("boom", answered).request_id == "sdk-py-answered"
    assert PipeshubError("boom", httpx.Response(500, request=request)).request_id == "sdk-py-sent"
