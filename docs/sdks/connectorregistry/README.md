# ConnectorRegistry

## Overview

Browse available connector types and their configuration schemas

### Available Operations

* [get_connector_registry](#get_connector_registry) - List available connector types
* [get_connector_schema](#get_connector_schema) - Get connector configuration schema
* [test_connector_connection](#test_connector_connection) - Test connector credentials before saving
* [get_connector_egress_ips](#get_connector_egress_ips) - Get the IP addresses connectors connect from

## get_connector_registry

Get all available connector types from the registry.

**Overview:**

The registry contains all connector types that can be configured as instances.
Each type has specific authentication requirements, supported scopes, and capabilities.

Each entry's `appGroup` (for example Google Workspace or Microsoft 365) and
`appCategories` say what kind of system it connects to.

**Filtering:**

Use `scope` to filter by team or personal connectors.
Use `search` to match words against the name, type, app group, description,
auth types and categories. The list is paged with `page` and `limit`.


### Example Usage

<!-- UsageSnippet language="python" operationID="getConnectorRegistry" method="get" path="/connectors/registry" -->
```python
import os
from pipeshub_sdk import Pipeshub, models


with Pipeshub(
    security=models.Security(
        bearer_auth=os.getenv("PIPESHUB_BEARER_AUTH", ""),
    ),
) as pipeshub:

    res = pipeshub.connector_registry.get_connector_registry(scope="team", page=1, limit=20)

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                                                                   | Type                                                                                                                                                                        | Required                                                                                                                                                                    | Description                                                                                                                                                                 | Example                                                                                                                                                                     |
| --------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `scope`                                                                                                                                                                     | [Optional[models.ConnectorRegistryScope]](../../models/connectorregistryscope.md)                                                                                           | :heavy_minus_sign:                                                                                                                                                          | Which connector types to list. Defaults to `team`.                                                                                                                          | team                                                                                                                                                                        |
| `page`                                                                                                                                                                      | *Optional[int]*                                                                                                                                                             | :heavy_minus_sign:                                                                                                                                                          | Page number                                                                                                                                                                 |                                                                                                                                                                             |
| `limit`                                                                                                                                                                     | *Optional[int]*                                                                                                                                                             | :heavy_minus_sign:                                                                                                                                                          | Items per page                                                                                                                                                              |                                                                                                                                                                             |
| `search`                                                                                                                                                                    | *Optional[str]*                                                                                                                                                             | :heavy_minus_sign:                                                                                                                                                          | Case-insensitive search across name, type, app group, description,<br/>auth types and categories. Every whitespace-separated word must match.<br/>                          |                                                                                                                                                                             |
| `is_authenticated`                                                                                                                                                          | *Optional[bool]*                                                                                                                                                            | :heavy_minus_sign:                                                                                                                                                          | Validated (must be `true` or `false`) but<br/>ignored by this endpoint: it filters nothing. The parameter exists<br/>because the query validator is shared with `GET /connectors`.<br/> |                                                                                                                                                                             |
| `is_active`                                                                                                                                                                 | *Optional[bool]*                                                                                                                                                            | :heavy_minus_sign:                                                                                                                                                          | Validated (must be `true` or `false`) but<br/>ignored by this endpoint: it filters nothing.<br/>                                                                            |                                                                                                                                                                             |
| `connector_type`                                                                                                                                                            | *Optional[str]*                                                                                                                                                             | :heavy_minus_sign:                                                                                                                                                          | Validated (must not be empty or blank: the value is trimmed before<br/>it is checked) but ignored by this endpoint: it filters nothing.<br/>                                |                                                                                                                                                                             |
| `retries`                                                                                                                                                                   | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                            | :heavy_minus_sign:                                                                                                                                                          | Configuration to override the default retry behavior of the client.                                                                                                         |                                                                                                                                                                             |

### Response

**[models.GetConnectorRegistryResponse](../../models/getconnectorregistryresponse.md)**

### Errors

| Error Type                  | Status Code                 | Content Type                |
| --------------------------- | --------------------------- | --------------------------- |
| errors.ErrorResponse        | 400, 401, 403, 404          | application/json            |
| errors.ErrorResponse        | 500, 503                    | application/json            |
| errors.PipeshubDefaultError | 4XX, 5XX                    | \*/\*                       |

## get_connector_schema

The configuration form for one connector type.

**Sections:**

- **auth:** `supportedAuthTypes`, and per auth type in `schemas` the fields to send in `config.auth` (by `name`) plus, for OAuth, the `redirectUri` path
- **sync:** `supportedStrategies`, `scheduledConfig` defaults, and the connector's own settings in `customFields` (sent in `config.sync` by `name`)
- **filters:** the `sync` and `indexing` filter fields; a field with `optionSourceType: dynamic` gets its values from `GET /connectors/{connectorId}/filters/{filterKey}/options`


### Example Usage

<!-- UsageSnippet language="python" operationID="getConnectorSchema" method="get" path="/connectors/registry/{connectorType}/schema" -->
```python
import os
from pipeshub_sdk import Pipeshub, models


with Pipeshub(
    security=models.Security(
        bearer_auth=os.getenv("PIPESHUB_BEARER_AUTH", ""),
    ),
) as pipeshub:

    res = pipeshub.connector_registry.get_connector_schema(connector_type="Jira")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         | Example                                                             |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `connector_type`                                                    | *str*                                                               | :heavy_check_mark:                                                  | Connector type: `type` from GET /connectors/registry                | Jira                                                                |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |                                                                     |

### Response

**[models.GetConnectorSchemaResponse](../../models/getconnectorschemaresponse.md)**

### Errors

| Error Type                  | Status Code                 | Content Type                |
| --------------------------- | --------------------------- | --------------------------- |
| errors.ErrorResponse        | 400, 401, 403, 404          | application/json            |
| errors.ErrorResponse        | 500, 503                    | application/json            |
| errors.PipeshubDefaultError | 4XX, 5XX                    | \*/\*                       |

## test_connector_connection

Try the auth settings from a connector's setup form without creating or
changing an instance.

**Overview:**

Only connector types whose schema has `supportsConnectionCheck: true`
can be tested. A failed check is not an error: the response is
`200` with `success: false` and a `message`
to show the user (for example a wrong password, an unknown database, or a
timeout because a firewall blocks PipesHub's IP address).

**Editing an instance:**

Pass `connectorId` to lay the settings over the instance's saved
ones, as `PUT /connectors/{connectorId}/config/auth` does. The
caller must be allowed to update that instance.

**Addresses:**

A check runs under the rules of the connector it is for. A personal
connector (any check by a non-admin, or with the `connectorId` of
a personal instance) can only reach servers on public addresses; any other
host gets `200` with `success: false` and one message
for every refused host. A team connector follows the deployment's
address policy.

**Access tokens:**

An OAuth access token or a personal access token can only test saved
settings: send `connectorId` with an empty `auth`. Any auth value from
a token is refused with `403`.


### Example Usage

<!-- UsageSnippet language="python" operationID="testConnectorConnection" method="post" path="/connectors/registry/{connectorType}/test-connection" -->
```python
import os
from pipeshub_sdk import Pipeshub, models


with Pipeshub(
    security=models.Security(
        bearer_auth=os.getenv("PIPESHUB_BEARER_AUTH", ""),
    ),
) as pipeshub:

    res = pipeshub.connector_registry.test_connector_connection(connector_type="PostgreSQL", auth={
        "host": "db.example.com",
        "port": "5432",
        "database": "analytics",
        "username": "reader",
        "password": "your-password",
    })

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                                                                                                           | Type                                                                                                                                                                                                                | Required                                                                                                                                                                                                            | Description                                                                                                                                                                                                         | Example                                                                                                                                                                                                             |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `connector_type`                                                                                                                                                                                                    | *str*                                                                                                                                                                                                               | :heavy_check_mark:                                                                                                                                                                                                  | Connector type as listed by `GET /connectors/registry` (its `type`),<br/>URL-encoded. The lookup is case-sensitive.<br/>                                                                                            | PostgreSQL                                                                                                                                                                                                          |
| `auth`                                                                                                                                                                                                              | Dict[str, *Any*]                                                                                                                                                                                                    | :heavy_check_mark:                                                                                                                                                                                                  | Auth values, keyed by the fields of the connector's auth schema                                                                                                                                                     | {<br/>"host": "db.example.com",<br/>"port": "5432",<br/>"database": "analytics",<br/>"username": "reader",<br/>"password": "your-password"<br/>}                                                                    |
| `auth_type`                                                                                                                                                                                                         | *Optional[str]*                                                                                                                                                                                                     | :heavy_minus_sign:                                                                                                                                                                                                  | The auth type the form was filled for, when the connector offers several<br/>(for example `KEY_PAIR` for Snowflake); `auth` then holds only that type's fields.<br/>When editing an instance, its saved auth type is kept.<br/> |                                                                                                                                                                                                                     |
| `connector_id`                                                                                                                                                                                                      | *Optional[str]*                                                                                                                                                                                                     | :heavy_minus_sign:                                                                                                                                                                                                  | Instance being edited; its saved auth values fill in fields left out.<br/>A secret sent as `••••••••` (the mask the config routes return) keeps the<br/>stored value; any other value that is sent replaces the saved one.<br/> |                                                                                                                                                                                                                     |
| `retries`                                                                                                                                                                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                                                                    | :heavy_minus_sign:                                                                                                                                                                                                  | Configuration to override the default retry behavior of the client.                                                                                                                                                 |                                                                                                                                                                                                                     |

### Response

**[models.TestConnectorConnectionResponse](../../models/testconnectorconnectionresponse.md)**

### Errors

| Error Type                  | Status Code                 | Content Type                |
| --------------------------- | --------------------------- | --------------------------- |
| errors.ErrorResponse        | 400, 401, 403, 404          | application/json            |
| errors.ErrorResponse        | 500, 503                    | application/json            |
| errors.PipeshubDefaultError | 4XX, 5XX                    | \*/\*                       |

## get_connector_egress_ips

Public IP addresses PipesHub's connectors use to reach external systems, for
users to allow in a database's or API's firewall.

Set by the deployment through `CONNECTOR_EGRESS_IPS`; otherwise
looked up by the connector service and cached. The list is empty when the
address cannot be determined, or when the deployment sets
`CONNECTOR_EGRESS_IPS=none`.


### Example Usage

<!-- UsageSnippet language="python" operationID="getConnectorEgressIps" method="get" path="/connectors/network/egress-ips" -->
```python
import os
from pipeshub_sdk import Pipeshub, models


with Pipeshub(
    security=models.Security(
        bearer_auth=os.getenv("PIPESHUB_BEARER_AUTH", ""),
    ),
) as pipeshub:

    res = pipeshub.connector_registry.get_connector_egress_ips()

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.GetConnectorEgressIpsResponse](../../models/getconnectoregressipsresponse.md)**

### Errors

| Error Type                  | Status Code                 | Content Type                |
| --------------------------- | --------------------------- | --------------------------- |
| errors.ErrorResponse        | 400, 401, 403               | application/json            |
| errors.ErrorResponse        | 500, 503                    | application/json            |
| errors.PipeshubDefaultError | 4XX, 5XX                    | \*/\*                       |