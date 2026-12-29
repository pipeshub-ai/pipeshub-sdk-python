# WebSearch

## Overview

Manage web search providers (DuckDuckGo, Serper, Tavily, Exa) and settings for internet search.

### Available Operations

* [get_web_search_providers](#get_web_search_providers) - Get all web search providers

## get_web_search_providers

Retrieve all configured web search providers and current web search settings.

**Authentication:** Session JWT or OAuth 2.0 access token via `Authorization: Bearer`.
OAuth tokens must include the `config:read` scope. Admin role is not required.

**API keys:** for anyone who isn't an org admin, each provider's `configuration.apiKey`
comes back as the placeholder `****************`, and so does `configuration.baseUrl`
(admins always get the stored address). Admins get the stored key masked too,
unless the server sets `HIDE_SECRET_CONFIG=false` or they reveal it. When updating a provider,
sending the placeholder back keeps the stored key.

Only stored providers are listed. `configured` is true when a stored provider that can
search is marked default; until then web search is off for chat and for agents that
have no provider of their own, and the UI asks an admin to set it up. DuckDuckGo is
listed only after an admin chose it. With nothing stored, `message` is
`No web search providers found`, `providers` is empty and the settings are the
defaults. Of the query string only `reveal` is read.


### Example Usage

<!-- UsageSnippet language="python" operationID="getWebSearchProviders" method="get" path="/configurationManager/web-search" -->
```python
import os
from pipeshub_sdk import Pipeshub, models


with Pipeshub(
    security=models.Security(
        bearer_auth=os.getenv("PIPESHUB_BEARER_AUTH", ""),
    ),
) as pipeshub:

    res = pipeshub.web_search.get_web_search_providers()

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                                                                                                                                                                                                            | Type                                                                                                                                                                                                                                                                                                                 | Required                                                                                                                                                                                                                                                                                                             | Description                                                                                                                                                                                                                                                                                                          |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `reveal`                                                                                                                                                                                                                                                                                                             | [Optional[models.RevealStoredSecrets]](../../models/revealstoredsecrets.md)                                                                                                                                                                                                                                          | :heavy_minus_sign:                                                                                                                                                                                                                                                                                                   | Set to `true` to receive stored secrets instead of placeholders. Honoured only for an<br/>admin's own configuration or, on a personal instance, for its owner, where the<br/>deployment allows it (see `GET /configurationManager/secretReveal`); ignored for<br/>personal access tokens, OAuth-app tokens and any other value.<br/> |
| `retries`                                                                                                                                                                                                                                                                                                            | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                                                                                                                                                                     | :heavy_minus_sign:                                                                                                                                                                                                                                                                                                   | Configuration to override the default retry behavior of the client.                                                                                                                                                                                                                                                  |

### Response

**[models.WebSearchProvidersResponse](../../models/websearchprovidersresponse.md)**

### Errors

| Error Type                  | Status Code                 | Content Type                |
| --------------------------- | --------------------------- | --------------------------- |
| errors.ErrorResponse        | 400, 401, 403               | application/json            |
| errors.ErrorResponse        | 500, 503                    | application/json            |
| errors.PipeshubDefaultError | 4XX, 5XX                    | \*/\*                       |