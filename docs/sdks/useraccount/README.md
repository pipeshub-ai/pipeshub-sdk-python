# UserAccount

## Overview

User authentication including multi-step MFA, password reset, OTP login, and token management

### Available Operations

* [init_auth](#init_auth) - Initialize authentication session
* [authenticate](#authenticate) - Authenticate user with credentials
* [refresh_token](#refresh_token) - Refresh access token
* [get_password_status](#get_password_status) - Get password status
* [send_password_setup_email](#send_password_setup_email) - Email a link to set a first password
* [reset_password](#reset_password) - Reset password

## init_auth

Start a server-side authentication session and discover which sign-in methods are
configured for the organization. This is the first step in the multi-step login flow.

**Request body (optional)**

- You may omit the body, send an empty JSON object `{}`, or send `{ "email": "..." }`.
- `email` in the body is optional and kept for legacy reasons; omitting it does not prevent
  initialization. The web client typically calls this endpoint without a body and sends
  `email` on `/authenticate` instead.
- When provided, `email` is stored on the session for correlation with subsequent steps.

**Flow:**

1. Call this endpoint (optional JSON body as above).
2. Receive a session token in the `x-session-token` response header.
3. Send that token on subsequent `/authenticate` requests (`x-session-token` header).
4. Use `allowedMethods` and `authProviders` from the response to render the login UI.

**Session token**

- Returned as header `x-session-token`.
- Required for `/authenticate` (and related steps) until it expires.

**Multi-factor authentication**

If the organization has MFA, complete multiple authentication steps; each step may
return the next step's allowed methods.


### Example Usage

<!-- UsageSnippet language="python" operationID="initAuth" method="post" path="/userAccount/initAuth" -->
```python
from pipeshub_sdk import Pipeshub


with Pipeshub() as pipeshub:

    res = pipeshub.user_account.init_auth(request={
        "email": "user@example.com",
    })

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `request`                                                           | [models.InitAuthRequest](../../models/initauthrequest.md)           | :heavy_check_mark:                                                  | The request object to use for the request.                          |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.InitAuthResponseResponse](../../models/initauthresponseresponse.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.ErrorResponse          | 400                           | application/json              |
| errors.RateLimitErrorResponse | 429                           | application/json              |
| errors.ErrorResponse          | 500, 503                      | application/json              |
| errors.PipeshubDefaultError   | 4XX, 5XX                      | \*/\*                         |

## authenticate

Authenticate a user using the specified method and credentials.
Requires a valid session token from `/initAuth`.

**Credential Formats by Method:**

- `password`: `{ "credentials": { "password": "your-password" } }`
- `otp`: `{ "credentials": { "otp": "123456" } }` (6-digit code, valid for 10 minutes)
- `google`: `{ "credentials": "google-id-token-string" }` or
  `{ "credentials": { "credential": "google-id-token-string" } }`
- `microsoft`: `{ "credentials": { "idToken": "..." } }` (only `idToken` is read)

SAML (`samlSso`) signs in through `/saml/signIn`, so this endpoint answers `400` for it.
Generic OAuth (`oauth`) and Azure AD (`azureAd`) sign-in were removed in 1.0 and are also
answered `400`. Azure AD accounts sign in with `microsoft`.

**Multi-Step Response:**

If organization uses MFA, successful authentication returns:
- `status: "success"` with `nextStep` and `allowedMethods` for next step

**Fully Authenticated Response:**

After completing all steps:
- `message: "Fully authenticated"` with `accessToken` (1hr) and `refreshToken` (7d)
- With `x-pipeshub-session: cookie` (the web app), the refresh token is not in the body: it
  is set as the HttpOnly `sessionCookie` cookie and the body says `session: cookie`

**Security:**

- Account locks for 24 hours after 10 consecutive failed attempts, and the owner is
  sent an email saying so. While it is locked, sign-in is refused with the same answer
  as a wrong password or code, even when the password or code is right
- CAPTCHA may be required if enabled (pass `cf-turnstile-response`)
- An email with no account gets the same status and message as a real account given
  a wrong password (`400`) or a wrong, missing or expired sign-in code (`401`)
- The session token is single-use for the final step: once tokens are returned the
  session is gone, and sending it again answers `401`

**Order of checks:** the session token is checked before the body, so a request
without a valid `x-session-token` answers `401` whatever its body holds.


### Example Usage

<!-- UsageSnippet language="python" operationID="authenticate" method="post" path="/userAccount/authenticate" -->
```python
from pipeshub_sdk import Pipeshub


with Pipeshub() as pipeshub:

    res = pipeshub.user_account.authenticate(x_session_token="<value>", method="microsoft", credentials={
        "password": "o_5N_tt72qMx3WV",
    })

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | Type                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | Required                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `x_session_token`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | *str*                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | :heavy_check_mark:                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | Session token received from `/initAuth` endpoint                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| `method`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | [models.Method](../../models/method.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | :heavy_check_mark:                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | Authentication method to use. It must be one the session's current step allows;<br/>any other value, known or not, is answered `400`.<br/>                                                                                                                                                                                                                                                                                                                                                                                           |
| `credentials`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | [models.Credentials](../../models/credentials.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | :heavy_check_mark:                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | Credentials based on the authentication method; the shape each method needs is<br/>listed above. The validator only checks that this is a non-empty string or an<br/>object whose `password`, `otp`, `token`, `code`, `accessToken` and `idToken`,<br/>when present, are strings; other fields of the object are passed through. An<br/>object without the field its method needs is refused later as a failed sign-in,<br/>not as a validation error: `microsoft` without `idToken` answers `400`, and a Google<br/>token that is not a JWT answers `401`.<br/> |
| `email`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | *Optional[str]*                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | :heavy_minus_sign:                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | The account's email. Used when the session was started without one<br/>(`/initAuth` with no `email`); when neither carries an email, password and<br/>code sign-in answer `500`. Ignored by the external-provider methods, which<br/>take the email from the provider.<br/>                                                                                                                                                                                                                                                          |
| `cf_turnstile_response`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | *Optional[str]*                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | :heavy_minus_sign:                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | Cloudflare Turnstile CAPTCHA token (optional, if CAPTCHA is enabled)                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| `retries`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | :heavy_minus_sign:                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | Configuration to override the default retry behavior of the client.                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |

### Response

**[models.AuthenticateResponse](../../models/authenticateresponse.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.ErrorResponse          | 400, 401, 403                 | application/json              |
| errors.RateLimitErrorResponse | 429                           | application/json              |
| errors.ErrorResponse          | 500, 503                      | application/json              |
| errors.PipeshubDefaultError   | 4XX, 5XX                      | \*/\*                         |

## refresh_token

Get a new access token using a valid refresh token.

**Usage:**

- Pass the refresh token as a Bearer token in the Authorization header, or (the web app)
  send no Authorization header and let the browser send the HttpOnly `sessionCookie`
- The cookie is read only from a page of this server: the `Origin` must be this server's
  host, `FRONTEND_PUBLIC_URL` or an `ALLOWED_ORIGINS` entry, and a `Sec-Fetch-Site:
  cross-site` request is refused (`403`). A bearer header is never origin-checked.
- With a bearer refresh token and `x-pipeshub-session: cookie`, the token is also set as
  the session cookie (how the web app moves a refresh token it kept in `localStorage`)
- A refused cookie (`401`) is cleared in the answer
- Any 4xx other than `429` is a refusal (`400` locked account, `401`, `403`): sign in again.
  A `5xx` or `429` is no verdict: keep the session and retry (the web app does)
- Returns a new access token and basic user information
- The request body and query string are not read

**Rotation:** a refresh replaces the refresh token. A cookie session gets the replacement as
the cookie (`Set-Cookie`); a bearer client gets it as `refreshToken` in the body and must keep it.
A bearer refresh rotates on an install with `PIPESHUB_HARDENED=true`, or when the client sends
`x-pipeshub-refresh-rotation: 1`; otherwise (the compatibility profile, an upgraded install) the
bearer token is kept, the answer has no `refreshToken`, and the same token works until it expires,
as before rotation existed. A token its sign-in already replaced is judged as below either way.
The replaced token is still answered for 60 seconds (another tab, a retry after a lost answer),
with the current token. Presented after that, it ends the sign-in it belongs to (`401`, the cookie
cleared, an `identity.session_replayed` entry on the organisation's audit chain): whoever holds
either token must sign in again. A rotated token keeps the sign-in's original end; refreshing
does not extend it.

**Token Lifetimes:**

- Access token: 24 hours (configurable via `ACCESS_TOKEN_EXPIRY` environment variable)
- Refresh token: 30 days (configurable via `REFRESH_TOKEN_EXPIRY` environment variable)

**Best Practices:**

- Call this endpoint before the access token expires
- Store the new access token and continue using it for authenticated requests
- If the refresh is refused (any 4xx other than `429`), redirect the user to the login flow;
  after a `5xx` or `429`, keep the session and retry later


### Example Usage

<!-- UsageSnippet language="python" operationID="refreshToken" method="post" path="/userAccount/refresh/token" -->
```python
import os
from pipeshub_sdk import Pipeshub, models


with Pipeshub() as pipeshub:

    res = pipeshub.user_account.refresh_token(security=models.RefreshTokenSecurity(
        scoped_token=os.getenv("PIPESHUB_SCOPED_TOKEN", ""),
    ))

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `security`                                                          | [models.RefreshTokenSecurity](../../refreshtokensecurity.md)        | :heavy_check_mark:                                                  | The security requirements to use for the request.                   |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.RefreshTokenResponse](../../models/refreshtokenresponse.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.ErrorResponse          | 400, 401, 403                 | application/json              |
| errors.RateLimitErrorResponse | 429                           | application/json              |
| errors.ErrorResponse          | 500                           | application/json              |
| errors.PipeshubDefaultError   | 4XX, 5XX                      | \*/\*                         |

## get_password_status

Returns whether the authenticated user has a password set. Users who signed in only through SSO do not.

Needs an interactive user session: an OAuth access token or a personal access token gets `403`.


### Example Usage

<!-- UsageSnippet language="python" operationID="getPasswordStatus" method="get" path="/userAccount/password/status" -->
```python
import os
from pipeshub_sdk import Pipeshub, models


with Pipeshub(
    security=models.Security(
        bearer_auth=os.getenv("PIPESHUB_BEARER_AUTH", ""),
    ),
) as pipeshub:

    res = pipeshub.user_account.get_password_status()

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.GetPasswordStatusResponse](../../models/getpasswordstatusresponse.md)**

### Errors

| Error Type                  | Status Code                 | Content Type                |
| --------------------------- | --------------------------- | --------------------------- |
| errors.ErrorResponse        | 401, 403                    | application/json            |
| errors.PipeshubDefaultError | 4XX, 5XX                    | \*/\*                       |

## send_password_setup_email

Sends the authenticated user a single-use link, to the email on their account, for setting a first password.
For users who have no password yet, for example those who signed in with Google. Users who already have one change it with `POST /userAccount/password/reset`.


### Example Usage

<!-- UsageSnippet language="python" operationID="sendPasswordSetupEmail" method="post" path="/userAccount/password/setup/email" -->
```python
import os
from pipeshub_sdk import Pipeshub, models


with Pipeshub(
    security=models.Security(
        bearer_auth=os.getenv("PIPESHUB_BEARER_AUTH", ""),
    ),
) as pipeshub:

    res = pipeshub.user_account.send_password_setup_email()

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.SendPasswordSetupEmailResponse](../../models/sendpasswordsetupemailresponse.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.ErrorResponse          | 400, 401, 403, 404            | application/json              |
| errors.RateLimitErrorResponse | 429                           | application/json              |
| errors.PipeshubDefaultError   | 4XX, 5XX                      | \*/\*                         |

## reset_password

Reset the password for the currently authenticated user.

**Overview:**

Allows a logged-in user to change their password by providing the current password and a new password.

**Order of checks:** these run before authentication, in this order:
- The app-wide body parsers refuse a body that is not valid JSON (`400`), a body past
  the size limits (`413`), and an unsupported content encoding or character set (`415`).
- The markup filter refuses a body field or query value that looks like markup (`400`).
- The global rate limiter, which counts for the account a genuine access token names and
  else per IP, answers `429` once its limit is exceeded.
- The query guard refuses a query parameter whose name starts with `$` or contains `.`,
  such as `?a.b=1` (`400`, `VALIDATION_ERROR`).

Only then is the access token read, before the body is validated, so a request
without a valid session token answers `401` (or `403` for a personal access token or
OAuth access token) whatever fields its body holds. Body fields other than the three
below are dropped by the validator, and the route handler ignores the query string.

**Effect on sessions:** the change ends refresh tokens issued before it. The response
carries a new access token.


### Example Usage

<!-- UsageSnippet language="python" operationID="resetPassword" method="post" path="/userAccount/password/reset" -->
```python
import os
from pipeshub_sdk import Pipeshub, models


with Pipeshub(
    security=models.Security(
        bearer_auth=os.getenv("PIPESHUB_BEARER_AUTH", ""),
    ),
) as pipeshub:

    res = pipeshub.user_account.reset_password(current_password="fR5Alu28cPCa984", new_password="vcFGz9GLaOB88kV")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                                                                                                                                                                   | Type                                                                                                                                                                                                                                                                        | Required                                                                                                                                                                                                                                                                    | Description                                                                                                                                                                                                                                                                 |
| --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `current_password`                                                                                                                                                                                                                                                          | *str*                                                                                                                                                                                                                                                                       | :heavy_check_mark:                                                                                                                                                                                                                                                          | The password the account has now. The validator treats it as optional; the handler then refuses a missing or empty value with `400`.                                                                                                                                        |
| `new_password`                                                                                                                                                                                                                                                              | *str*                                                                                                                                                                                                                                                                       | :heavy_check_mark:                                                                                                                                                                                                                                                          | The new password: at least 8 characters with an uppercase letter, a<br/>lowercase letter, a digit and a symbol (not a letter A-Z, digit or space), at most 72 bytes, and<br/>different from the current one. A value that breaks these rules is<br/>refused by the handler with `400`.<br/> |
| `cf_turnstile_response`                                                                                                                                                                                                                                                     | *Optional[str]*                                                                                                                                                                                                                                                             | :heavy_minus_sign:                                                                                                                                                                                                                                                          | Cloudflare Turnstile CAPTCHA token (required when Turnstile is configured server-side)                                                                                                                                                                                      |
| `retries`                                                                                                                                                                                                                                                                   | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                                                                                                                            | :heavy_minus_sign:                                                                                                                                                                                                                                                          | Configuration to override the default retry behavior of the client.                                                                                                                                                                                                         |

### Response

**[models.AuthenticatedPasswordResetResponse](../../models/authenticatedpasswordresetresponse.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.ErrorResponse          | 400, 401, 403, 404            | application/json              |
| errors.RateLimitErrorResponse | 429                           | application/json              |
| errors.ErrorResponse          | 500                           | application/json              |
| errors.PipeshubDefaultError   | 4XX, 5XX                      | \*/\*                         |