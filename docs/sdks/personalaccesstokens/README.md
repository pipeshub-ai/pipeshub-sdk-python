# PersonalAccessTokens

## Overview

Self-service, long-lived, scoped, revocable credentials that act as their
creator — unlike an OAuth app's `client_credentials` flow, which acts as
the app.

**Who can create one**
- **Any authenticated org member** — unlike OAuth apps, this is
  deliberately not admin-gated.

**Session only**
- Every `/personal-access-tokens/*` route requires the user's interactive
  session JWT. OAuth access tokens and personal access tokens (`phpat_...`)
  are rejected with `403`. `scopes` is capped by the caller's role, not by
  the caller's own token, so a narrowly scoped token could otherwise
  mint itself a full-scope, non-expiring PAT.

**How it's issued**
- Minted through the same OAuth access-token machinery as `/oauth2/token`,
  against one lazily-created, per-org synthetic OAuth app
  (`clientId: pat-system:<orgId>`) that every PAT in that org shares.
  That app is hidden from `/oauth-clients/*` — it never appears in your
  own OAuth app list and can't be managed through those routes.
- The raw token is prefixed `phpat_` ahead of the underlying JWT (see the
  `bearerAuth` security scheme) so it's recognizable to secret scanners.
  It's shown exactly once, at creation.

**Expiry and scopes**
- `expiryDays`: `7`, `30` (default), `90`, or `365`.
- A PAT may carry any scope an OAuth app registered by the same user
  may carry (admin-only scopes for org admins only), except a scope from
  the stock `MCP_SCOPES` list that the instance's `MCP_SCOPES` leaves out.
- Scopes default to the instance's `MCP_SCOPES` set (cut to what the
  caller may hold) if none are requested; `GET
  /personal-access-tokens/scopes` lists what's available.

**What a token can see**
- `knowledgeLimit` on create limits the token to the sources, record
  groups, folders and records it names; omit it for everything the
  owner can see.
- `PATCH /personal-access-tokens/{tokenId}` changes it later. The token
  and its secret stay the same, and the new limit applies from the
  token's next request.

**Admin visibility**
- Regular members only ever see and revoke their own tokens.
- Org admins can list and revoke *any* member's token via
  `/personal-access-tokens/admin*` — for incident response (a departed
  employee, a compromised laptop) — without needing the OAuth app CRUD
  access described above.


### Available Operations

* [list_personal_access_tokens](#list_personal_access_tokens) - List your own personal access tokens
* [create_personal_access_token](#create_personal_access_token) - Create a personal access token
* [list_personal_access_token_scopes](#list_personal_access_token_scopes) - List scopes available for a new personal access token
* [update_personal_access_token_knowledge_limit](#update_personal_access_token_knowledge_limit) - Change what one of your own personal access tokens can see
* [revoke_personal_access_token](#revoke_personal_access_token) - Revoke one of your own personal access tokens
* [admin_list_personal_access_tokens](#admin_list_personal_access_tokens) - Admin: list every active personal access token in the org
* [admin_revoke_personal_access_token](#admin_revoke_personal_access_token) - Admin: revoke any user's personal access token by id

## list_personal_access_tokens

Lists the caller's own active (non-revoked, unexpired) personal
access tokens, newest first, capped at 100 rows server-side. Never
returns another user's tokens — see `GET /personal-access-tokens/admin`
for the org-admin, cross-user view. The handler reads no query parameters
and ignores any that are sent.

Shares the same per-user rate limiter as `/oauth-clients/*`
(default 1000 req/min, `MAX_OAUTH_CLIENT_REQUESTS_PER_MINUTE`).

Needs an interactive user session: an OAuth access token or a personal access token gets `403`.


### Example Usage

<!-- UsageSnippet language="python" operationID="listPersonalAccessTokens" method="get" path="/personal-access-tokens" -->
```python
import os
from pipeshub_sdk import Pipeshub, models


with Pipeshub(
    security=models.Security(
        bearer_auth=os.getenv("PIPESHUB_BEARER_AUTH", ""),
    ),
) as pipeshub:

    res = pipeshub.personal_access_tokens.list_personal_access_tokens()

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.ListPatResponse](../../models/listpatresponse.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.ErrorResponse          | 400, 401, 403                 | application/json              |
| errors.RateLimitErrorResponse | 429                           | application/json              |
| errors.ErrorResponse          | 500                           | application/json              |
| errors.PipeshubDefaultError   | 4XX, 5XX                      | \*/\*                         |

## create_personal_access_token

Mints a new personal access token for the caller. Deliberately not
admin-gated — any authenticated org member may create their own,
unlike OAuth app registration.

The token is minted against a lazily-created, per-org synthetic
OAuth app (`clientId: pat-system:<orgId>`) shared by every PAT in
that org — the same signing, hashing, and revocation machinery as
`/oauth2/token`, reused rather than duplicated.

`scopes` is validated against the caller's role, as for an OAuth app
the caller registers: a member may request any scope except the
admin-only ones, an org admin any scope. A scope from the stock
`MCP_SCOPES` list that the instance's `MCP_SCOPES` leaves out is
refused, so an operator can still narrow PATs that way.

**Session only.** The bearer token must be the user's interactive
session JWT. OAuth access tokens and personal access tokens
(`phpat_...`) are rejected with `403`, so a token that is already
issued cannot mint another with wider scopes or a longer life.

The response's `accessToken` is shown **once**; only its SHA-256
hash is stored. It's prefixed `phpat_` (see the `bearerAuth`
security scheme).


### Example Usage

<!-- UsageSnippet language="python" operationID="createPersonalAccessToken" method="post" path="/personal-access-tokens" -->
```python
import os
from pipeshub_sdk import Pipeshub, models


with Pipeshub(
    security=models.Security(
        bearer_auth=os.getenv("PIPESHUB_BEARER_AUTH", ""),
    ),
) as pipeshub:

    res = pipeshub.personal_access_tokens.create_personal_access_token(name="Claude Desktop", scopes=[
        "kb:read",
        "semantic:write",
    ], expiry_days=30)

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | Type                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | Required                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | Example                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `name`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | *str*                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | :heavy_check_mark:                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | Label to help you recognize the token later                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | Claude Desktop                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| `scopes`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | List[*str*]                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | :heavy_minus_sign:                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | Scopes to grant. Each must be one an OAuth app registered by the<br/>caller may carry (admin-only scopes for org admins only), and not a<br/>scope from the stock `MCP_SCOPES` list that the instance's<br/>`MCP_SCOPES` leaves out. Defaults to the instance's `MCP_SCOPES`,<br/>cut to those, if omitted.<br/>                                                                                                                                                                                                                                                                                                              | [<br/>"kb:read",<br/>"semantic:write"<br/>]                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| `expiry_days`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | [Optional[models.ExpiryDays]](../../models/expirydays.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | :heavy_minus_sign:                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | Token lifetime in days. Defaults to `30` if omitted. Any other<br/>value, including `"never"`, `null` and the string `"30"`, is a<br/>`400` validation error. Tokens created earlier keep the<br/>expiry they were issued with.<br/>                                                                                                                                                                                                                                                                                                                                                                                          | 30                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| `knowledge_limit`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | [Optional[models.KnowledgeLimit]](../../models/knowledgelimit.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | :heavy_minus_sign:                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | What a connected app may see: an OAuth app's limit is picked by its<br/>creator and holds for every user who connects it; a personal access<br/>token's by its owner. Search, chat, agent chat and every record read by<br/>id stay inside it, and inside the connecting user's own permissions.<br/>Omit it for everything the user can see. Sent, it must name at least one id and at<br/>most 50 in all, since it is signed into every token the app gets. A<br/>personal access token's owner can change its limit later with<br/>`PATCH /personal-access-tokens/{tokenId}`; the stored limit, not the<br/>signed one, is then what the token can reach.<br/> |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| `retries`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | :heavy_minus_sign:                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | Configuration to override the default retry behavior of the client.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |

### Response

**[models.CreatePatResponse](../../models/createpatresponse.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.ErrorResponse          | 400, 401, 403                 | application/json              |
| errors.RateLimitErrorResponse | 429                           | application/json              |
| errors.ErrorResponse          | 500                           | application/json              |
| errors.PipeshubDefaultError   | 4XX, 5XX                      | \*/\*                         |

## list_personal_access_token_scopes

Returns the scopes the caller may grant a new PAT as a flat array of
scope definitions, for populating the create-token scope picker: what
`GET /oauth-clients/scopes` offers the same caller (admin-only scopes
for org admins only), less `offline_access` (a PAT gets no refresh
token) and any stock `MCP_SCOPES` scope the instance's `MCP_SCOPES`
leaves out.
Unlike that route, it is **not** grouped by category. The handler reads no query
parameters and ignores any that are sent.

Needs an interactive user session: an OAuth access token or a personal access token gets `403`.


### Example Usage

<!-- UsageSnippet language="python" operationID="listPersonalAccessTokenScopes" method="get" path="/personal-access-tokens/scopes" -->
```python
import os
from pipeshub_sdk import Pipeshub, models


with Pipeshub(
    security=models.Security(
        bearer_auth=os.getenv("PIPESHUB_BEARER_AUTH", ""),
    ),
) as pipeshub:

    res = pipeshub.personal_access_tokens.list_personal_access_token_scopes()

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.PatScopesListResponse](../../models/patscopeslistresponse.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.ErrorResponse          | 400, 401, 403                 | application/json              |
| errors.RateLimitErrorResponse | 429                           | application/json              |
| errors.ErrorResponse          | 500                           | application/json              |
| errors.PipeshubDefaultError   | 4XX, 5XX                      | \*/\*                         |

## update_personal_access_token_knowledge_limit

Replaces the token's knowledge limit, scoped to
`{tokenId, clientId, callerUserId}`: a caller can only change their own
live (not revoked, not expired) token. The token and its secret stay
the same, so nothing that uses it needs updating. The new limit applies
from the token's next request, and never reaches more than the owner
can see. Send `null` to let the token see everything its owner can.

Session only, like every `/personal-access-tokens/*` route: a token can
never change its own limit.


### Example Usage

<!-- UsageSnippet language="python" operationID="updatePersonalAccessTokenKnowledgeLimit" method="patch" path="/personal-access-tokens/{tokenId}" example="onlyPicked" -->
```python
import os
from pipeshub_sdk import Pipeshub, models


with Pipeshub(
    security=models.Security(
        bearer_auth=os.getenv("PIPESHUB_BEARER_AUTH", ""),
    ),
) as pipeshub:

    res = pipeshub.personal_access_tokens.update_personal_access_token_knowledge_limit(token_id="<id>", knowledge_limit={
        "apps": [
            "3f1c2a4e-9b7d-4c1a-8e2f-5a6b7c8d9e0f",
        ],
        "record_groups": [],
        "records": [
            "8a7b6c5d-4e3f-4a1b-9c8d-7e6f5a4b3c2d",
        ],
    })

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                                                                                                      | Type                                                                                                                                                                                                           | Required                                                                                                                                                                                                       | Description                                                                                                                                                                                                    |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `token_id`                                                                                                                                                                                                     | *str*                                                                                                                                                                                                          | :heavy_check_mark:                                                                                                                                                                                             | Personal access token ID                                                                                                                                                                                       |
| `knowledge_limit`                                                                                                                                                                                              | [Nullable[models.UpdatePatKnowledgeLimitRequestKnowledgeLimit]](../../models/updatepatknowledgelimitrequestknowledgelimit.md)                                                                                  | :heavy_check_mark:                                                                                                                                                                                             | What the token may see from now on, the same shape as<br/>`KnowledgeLimit`, or `null` for everything its owner can see<br/>(including sources added later). Sent, it must name at least one<br/>id and at most 50 in all.<br/> |
| `retries`                                                                                                                                                                                                      | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                                                               | :heavy_minus_sign:                                                                                                                                                                                             | Configuration to override the default retry behavior of the client.                                                                                                                                            |

### Response

**[models.UpdatePatKnowledgeLimitResponse](../../models/updatepatknowledgelimitresponse.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.ErrorResponse          | 400, 401, 403, 404            | application/json              |
| errors.RateLimitErrorResponse | 429                           | application/json              |
| errors.ErrorResponse          | 500                           | application/json              |
| errors.PipeshubDefaultError   | 4XX, 5XX                      | \*/\*                         |

## revoke_personal_access_token

Revokes a token by id, scoped to `{tokenId, clientId, callerUserId}`
— a caller can never revoke another user's token through this route,
even though everyone in the org shares the same underlying
`pat-system:<orgId>` client. Revocation takes effect immediately: the
token's next verification attempt fails, including one already in
flight.

Needs an interactive user session: an OAuth access token or a personal access token gets `403`.


### Example Usage

<!-- UsageSnippet language="python" operationID="revokePersonalAccessToken" method="delete" path="/personal-access-tokens/{tokenId}" -->
```python
import os
from pipeshub_sdk import Pipeshub, models


with Pipeshub(
    security=models.Security(
        bearer_auth=os.getenv("PIPESHUB_BEARER_AUTH", ""),
    ),
) as pipeshub:

    res = pipeshub.personal_access_tokens.revoke_personal_access_token(token_id="<id>", reason="rotated")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                                                                                  | Type                                                                                                                                                                                       | Required                                                                                                                                                                                   | Description                                                                                                                                                                                | Example                                                                                                                                                                                    |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `token_id`                                                                                                                                                                                 | *str*                                                                                                                                                                                      | :heavy_check_mark:                                                                                                                                                                         | Personal access token ID                                                                                                                                                                   |                                                                                                                                                                                            |
| `reason`                                                                                                                                                                                   | *Optional[str]*                                                                                                                                                                            | :heavy_minus_sign:                                                                                                                                                                         | Stored on the revocation for auditing. There is no body validator:<br/>a `reason` that is not a string is ignored rather than refused, and<br/>the revocation goes ahead with the default reason.<br/> | rotated                                                                                                                                                                                    |
| `retries`                                                                                                                                                                                  | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                                           | :heavy_minus_sign:                                                                                                                                                                         | Configuration to override the default retry behavior of the client.                                                                                                                        |                                                                                                                                                                                            |

### Response

**[models.RevokePatResponse](../../models/revokepatresponse.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.ErrorResponse          | 400, 401, 403, 404            | application/json              |
| errors.RateLimitErrorResponse | 429                           | application/json              |
| errors.ErrorResponse          | 500                           | application/json              |
| errors.PipeshubDefaultError   | 4XX, 5XX                      | \*/\*                         |

## admin_list_personal_access_tokens

Lists every active personal access token across every member of the
org, and the unexpired ones that stopped working when their owner was
removed (`isRevoked: true`), paginated, with each token's owner attached (including owners
who've since been deleted from the org — see `ownerDeleted` on
`AdminPatListItem`). For incident response: a departed employee or a
compromised laptop, where only the token's own creator could
otherwise see or revoke it.

Requires org-admin privileges (`userAdminCheck`): a non-admin caller
gets `403` (`ForbiddenError`, message
"You need admin access to do this. Ask an admin in your organisation.").
The admin check runs before the query is validated, so a non-admin gets
`403` even for an invalid `page` or `limit`. Query parameters other than
`page` and `limit` are ignored. A page past the end answers `200` with an
empty `data` array.

Needs an interactive user session: an OAuth access token or a personal access token gets `403`.


### Example Usage

<!-- UsageSnippet language="python" operationID="adminListPersonalAccessTokens" method="get" path="/personal-access-tokens/admin" -->
```python
import os
from pipeshub_sdk import Pipeshub, models


with Pipeshub(
    security=models.Security(
        bearer_auth=os.getenv("PIPESHUB_BEARER_AUTH", ""),
    ),
) as pipeshub:

    res = pipeshub.personal_access_tokens.admin_list_personal_access_tokens(page=1, limit=100)

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `page`                                                              | *Optional[int]*                                                     | :heavy_minus_sign:                                                  | Page number (defaults to `1` when omitted or empty)                 |
| `limit`                                                             | *Optional[int]*                                                     | :heavy_minus_sign:                                                  | Items per page (defaults to `100` when omitted or empty; max 100)   |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.AdminPatListResponse](../../models/adminpatlistresponse.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.ErrorResponse          | 400, 401, 403                 | application/json              |
| errors.RateLimitErrorResponse | 429                           | application/json              |
| errors.ErrorResponse          | 500                           | application/json              |
| errors.PipeshubDefaultError   | 4XX, 5XX                      | \*/\*                         |

## admin_revoke_personal_access_token

Revokes a token by id, scoped to the org's PAT client but **not** to
a specific owning user — the admin counterpart to
`DELETE /personal-access-tokens/{tokenId}`. Requires org-admin
privileges (`userAdminCheck`); a non-admin caller gets `403`
(`ForbiddenError`), same as `GET /personal-access-tokens/admin`.

A token that stopped working when its owner was removed (`isRevoked: true`
in that list) leaves the list.

Needs an interactive user session: an OAuth access token or a personal access token gets `403`.


### Example Usage

<!-- UsageSnippet language="python" operationID="adminRevokePersonalAccessToken" method="delete" path="/personal-access-tokens/admin/{tokenId}" -->
```python
import os
from pipeshub_sdk import Pipeshub, models


with Pipeshub(
    security=models.Security(
        bearer_auth=os.getenv("PIPESHUB_BEARER_AUTH", ""),
    ),
) as pipeshub:

    res = pipeshub.personal_access_tokens.admin_revoke_personal_access_token(token_id="<id>", reason="rotated")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                                                                                  | Type                                                                                                                                                                                       | Required                                                                                                                                                                                   | Description                                                                                                                                                                                | Example                                                                                                                                                                                    |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `token_id`                                                                                                                                                                                 | *str*                                                                                                                                                                                      | :heavy_check_mark:                                                                                                                                                                         | Personal access token ID                                                                                                                                                                   |                                                                                                                                                                                            |
| `reason`                                                                                                                                                                                   | *Optional[str]*                                                                                                                                                                            | :heavy_minus_sign:                                                                                                                                                                         | Stored on the revocation for auditing. There is no body validator:<br/>a `reason` that is not a string is ignored rather than refused, and<br/>the revocation goes ahead with the default reason.<br/> | rotated                                                                                                                                                                                    |
| `retries`                                                                                                                                                                                  | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                                           | :heavy_minus_sign:                                                                                                                                                                         | Configuration to override the default retry behavior of the client.                                                                                                                        |                                                                                                                                                                                            |

### Response

**[models.RevokePatResponse](../../models/revokepatresponse.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.ErrorResponse          | 400, 401, 403, 404            | application/json              |
| errors.RateLimitErrorResponse | 429                           | application/json              |
| errors.ErrorResponse          | 500                           | application/json              |
| errors.PipeshubDefaultError   | 4XX, 5XX                      | \*/\*                         |