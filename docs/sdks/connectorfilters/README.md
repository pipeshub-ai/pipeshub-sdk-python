# ConnectorFilters

## Overview

Dynamic filter options for selecting which data to sync

### Available Operations

* [get_connector_filters](#get_connector_filters) - Get filter options
* [~~save_connector_filters~~](#save_connector_filters) - Save filter selections (deprecated) :warning: **Deprecated**
* [get_filter_field_options](#get_filter_field_options) - Get dynamic filter options

## get_connector_filters

Get available filter options for a connector.

**Overview:**

Returns filter fields that can be used to limit what data is synced.
For example, a Google Drive connector might offer filters for
specific folders or file types.

**Dynamic Filters:**

Some filter fields have `dynamic: true` (i.e.
`optionSourceType: dynamic`), meaning their options are
loaded separately via the filter options endpoint.
For such fields, call
`GET /connectors/{connectorId}/filters/{filterKey}/options`.
When scoping options to a specific parent (e.g. GitLab projects within
a selected group), pass the parent paths via the
`contextGroupPath` query parameter on that endpoint.

**Which connectors answer:**

An `OAUTH` connector answers once it has completed sign-in. A connector with
any other auth type (`API_TOKEN`, `BEARER_TOKEN`,
`OAUTH_ADMIN_CONSENT`, `BASIC_AUTH`, `ACCESS_KEY`,
`KEY_PAIR`, `IAM_ROLE`, `ACCOUNT_KEY`, `CONNECTION_STRING`, `ENTRA_ID`, `CUSTOM`) answers once its settings,
including the auth section, are saved. A `NONE` connector (for example RSS)
needs saved settings but no auth section. Otherwise the request is refused with
`400`.


### Example Usage

<!-- UsageSnippet language="python" operationID="getConnectorFilters" method="get" path="/connectors/{connectorId}/filters" -->
```python
import os
from pipeshub_sdk import Pipeshub, models


with Pipeshub(
    security=models.Security(
        bearer_auth=os.getenv("PIPESHUB_BEARER_AUTH", ""),
    ),
) as pipeshub:

    res = pipeshub.connector_filters.get_connector_filters(connector_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                                                                                    | Type                                                                                                                                                                                         | Required                                                                                                                                                                                     | Description                                                                                                                                                                                  |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `connector_id`                                                                                                                                                                               | *str*                                                                                                                                                                                        | :heavy_check_mark:                                                                                                                                                                           | Connector instance ID: 1-64 letters, digits, `_` or `-`<br/>(`400 VALIDATION_ERROR` otherwise). An ID that decodes to an unsafe<br/>path segment is refused with `400` before the token is checked.<br/> |
| `retries`                                                                                                                                                                                    | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                                             | :heavy_minus_sign:                                                                                                                                                                           | Configuration to override the default retry behavior of the client.                                                                                                                          |

### Response

**[models.GetConnectorFiltersResponse](../../models/getconnectorfiltersresponse.md)**

### Errors

| Error Type                  | Status Code                 | Content Type                |
| --------------------------- | --------------------------- | --------------------------- |
| errors.ErrorResponse        | 400, 401, 403, 404          | application/json            |
| errors.ErrorResponse        | 500, 503                    | application/json            |
| errors.PipeshubDefaultError | 4XX, 5XX                    | \*/\*                       |

## ~~save_connector_filters~~

**Deprecated.** Save filters with
`PUT /connectors/{connectorId}/config/filters-sync` instead, which is what the
PipesHub app uses. That route takes `{sync?, filters?: {sync, indexing}}`. It ignores the
flat `filters` map this one takes: the call still returns 200, but nothing is saved.
It also refuses while the connector is active, so disable it first.
This endpoint will be removed in a future release.

What this endpoint saves goes to `filters.values`, which sync does not read:
sync reads `filters.sync` and `filters.indexing`.

Save the user's filter selections for a connector.

**Request:**

`filters` must hold at least one entry: `{"filters": {}}` is
refused with `400`. The server stores whatever it is given under the
connector's saved filter values without checking it against the filter schema.
Use `PUT /connectors/{connectorId}/config/filters-sync` to save typed
sync and indexing filters.


> :warning: **DEPRECATED**: Use PUT /connectors/{connectorId}/config/filters-sync instead, with a body of {sync?, filters?: {sync, indexing}} (the flat filters map this route takes is ignored there: the call returns 200 and saves none of it), and only while the connector is disabled. This endpoint will be removed in a future release..

### Example Usage

<!-- UsageSnippet language="python" operationID="saveConnectorFilters" method="post" path="/connectors/{connectorId}/filters" -->
```python
import os
from pipeshub_sdk import Pipeshub, models


with Pipeshub(
    security=models.Security(
        bearer_auth=os.getenv("PIPESHUB_BEARER_AUTH", ""),
    ),
) as pipeshub:

    res = pipeshub.connector_filters.save_connector_filters(connector_id="<id>", filters={
        "folders": [
            {
                "id": "folder_123",
                "name": "Documents",
            },
            {
                "id": "folder_456",
                "name": "Reports",
            },
        ],
        "fileTypes": [
            "pdf",
            "docx",
        ],
        "modifiedAfter": "2024-01-01",
    })

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                                                                                                            | Type                                                                                                                                                                                                                 | Required                                                                                                                                                                                                             | Description                                                                                                                                                                                                          | Example                                                                                                                                                                                                              |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `connector_id`                                                                                                                                                                                                       | *str*                                                                                                                                                                                                                | :heavy_check_mark:                                                                                                                                                                                                   | Connector instance ID. Unlike `GET` on this path, not checked for<br/>shape: an ID that matches no instance is a `404`. An ID that decodes<br/>to an unsafe path segment is refused with `400` before the token is checked.<br/> |                                                                                                                                                                                                                      |
| `filters`                                                                                                                                                                                                            | Dict[str, *Any*]                                                                                                                                                                                                     | :heavy_check_mark:                                                                                                                                                                                                   | Filter values to save (structure depends on connector's filter schema). Must not be empty.                                                                                                                           | {<br/>"folders": [<br/>{<br/>"id": "folder_123",<br/>"name": "Documents"<br/>},<br/>{<br/>"id": "folder_456",<br/>"name": "Reports"<br/>}<br/>],<br/>"fileTypes": [<br/>"pdf",<br/>"docx"<br/>],<br/>"modifiedAfter": "2024-01-01"<br/>} |
| `retries`                                                                                                                                                                                                            | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                                                                     | :heavy_minus_sign:                                                                                                                                                                                                   | Configuration to override the default retry behavior of the client.                                                                                                                                                  |                                                                                                                                                                                                                      |

### Response

**[models.SaveConnectorFiltersResponse](../../models/saveconnectorfiltersresponse.md)**

### Errors

| Error Type                  | Status Code                 | Content Type                |
| --------------------------- | --------------------------- | --------------------------- |
| errors.ErrorResponse        | 400, 401, 403, 404, 409     | application/json            |
| errors.ErrorResponse        | 500, 503                    | application/json            |
| errors.PipeshubDefaultError | 4XX, 5XX                    | \*/\*                       |

## get_filter_field_options

Get options for a dynamic filter field with pagination.

**Overview:**

For filters with `optionSourceType: dynamic`, options are loaded
from the connected service. This supports pagination and search. The
connector is started on demand with its saved credentials, so the
connected service must be reachable.

**Scoped options (GitLab):**

When fetching options for the `project_ids` filter key, pass
one or more `contextGroupPath` query parameters to restrict
the returned repositories to those that belong to the specified GitLab
group namespace paths (e.g. `myorg/team`). This is used to
populate the project filter after the user has selected groups. Other
connectors accept and ignore both group path parameters.

**Examples:**

- Google Drive folders list
- Slack channels list
- Confluence spaces list
- GitLab groups list (`filterKey=group_ids`)
- GitLab projects scoped to groups (`filterKey=project_ids&contextGroupPath=myorg/team`)

**Labels of saved values:**

Pass the values a filter has saved as repeated `ids` parameters to get their labels instead of a
page of options, so a form can show them again (a renamed folder shows its new name). The answer holds one
option per value that still names something, with that value as its `id`, and `missing`
lists the values that name nothing any more. A connector that cannot look a filter's values up answers no
options and no `missing`.

Query parameters other than the seven below are dropped without an error.


### Example Usage

<!-- UsageSnippet language="python" operationID="getFilterFieldOptions" method="get" path="/connectors/{connectorId}/filters/{filterKey}/options" -->
```python
import os
from pipeshub_sdk import Pipeshub, models


with Pipeshub(
    security=models.Security(
        bearer_auth=os.getenv("PIPESHUB_BEARER_AUTH", ""),
    ),
) as pipeshub:

    res = pipeshub.connector_filters.get_filter_field_options(connector_id="<id>", filter_key="buckets", page=1, limit=20)

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                                                                                                                                                                                                                                                           | Type                                                                                                                                                                                                                                                                                                                                                                | Required                                                                                                                                                                                                                                                                                                                                                            | Description                                                                                                                                                                                                                                                                                                                                                         | Example                                                                                                                                                                                                                                                                                                                                                             |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `connector_id`                                                                                                                                                                                                                                                                                                                                                      | *str*                                                                                                                                                                                                                                                                                                                                                               | :heavy_check_mark:                                                                                                                                                                                                                                                                                                                                                  | Connector instance ID                                                                                                                                                                                                                                                                                                                                               |                                                                                                                                                                                                                                                                                                                                                                     |
| `filter_key`                                                                                                                                                                                                                                                                                                                                                        | *str*                                                                                                                                                                                                                                                                                                                                                               | :heavy_check_mark:                                                                                                                                                                                                                                                                                                                                                  | Filter field key, the `name` of a field in the connector type's<br/>`config.filters` (`GET /connectors/registry/{connectorType}/schema`).<br/>An unsafe path segment is refused with `400` before the token is checked.<br/>                                                                                                                                        | buckets                                                                                                                                                                                                                                                                                                                                                             |
| `page`                                                                                                                                                                                                                                                                                                                                                              | *Optional[int]*                                                                                                                                                                                                                                                                                                                                                     | :heavy_minus_sign:                                                                                                                                                                                                                                                                                                                                                  | Page number. An empty value is refused.                                                                                                                                                                                                                                                                                                                             |                                                                                                                                                                                                                                                                                                                                                                     |
| `limit`                                                                                                                                                                                                                                                                                                                                                             | *Optional[int]*                                                                                                                                                                                                                                                                                                                                                     | :heavy_minus_sign:                                                                                                                                                                                                                                                                                                                                                  | Page size, 1 to 100. A value above 100 or an empty value is refused<br/>by the gateway's validator ("Limit must be between 1 and 100.").<br/>                                                                                                                                                                                                                       |                                                                                                                                                                                                                                                                                                                                                                     |
| `search`                                                                                                                                                                                                                                                                                                                                                            | *Optional[str]*                                                                                                                                                                                                                                                                                                                                                     | :heavy_minus_sign:                                                                                                                                                                                                                                                                                                                                                  | Search term for filtering options                                                                                                                                                                                                                                                                                                                                   |                                                                                                                                                                                                                                                                                                                                                                     |
| `cursor`                                                                                                                                                                                                                                                                                                                                                            | *Optional[str]*                                                                                                                                                                                                                                                                                                                                                     | :heavy_minus_sign:                                                                                                                                                                                                                                                                                                                                                  | Cursor for cursor-based pagination, passed on to connectors that page by cursor                                                                                                                                                                                                                                                                                     |                                                                                                                                                                                                                                                                                                                                                                     |
| `context_group_path`                                                                                                                                                                                                                                                                                                                                                | List[*str*]                                                                                                                                                                                                                                                                                                                                                         | :heavy_minus_sign:                                                                                                                                                                                                                                                                                                                                                  | One or more GitLab group namespace paths (e.g. `myorg/team`).<br/>When provided for the `project_ids` filter key, the returned<br/>options are scoped to repositories that belong to those groups.<br/>Repeat the parameter for multiple groups:<br/>`?contextGroupPath=groupA&contextGroupPath=groupB`. Blank values<br/>are dropped.<br/>                         |                                                                                                                                                                                                                                                                                                                                                                     |
| `exclude_context_group_path`                                                                                                                                                                                                                                                                                                                                        | List[*str*]                                                                                                                                                                                                                                                                                                                                                         | :heavy_minus_sign:                                                                                                                                                                                                                                                                                                                                                  | One or more GitLab group namespace paths to exclude. When provided<br/>for the `project_ids` filter key, the returned options omit<br/>repositories that belong to those groups (used when the<br/>`group_ids` sync filter is `not_in`). Repeat the parameter for<br/>multiple groups:<br/>`?excludeContextGroupPath=groupA&excludeContextGroupPath=groupB`.<br/>Blank values are dropped.<br/> |                                                                                                                                                                                                                                                                                                                                                                     |
| `ids`                                                                                                                                                                                                                                                                                                                                                               | List[*str*]                                                                                                                                                                                                                                                                                                                                                         | :heavy_minus_sign:                                                                                                                                                                                                                                                                                                                                                  | Saved values of this filter to look up instead of listing options,<br/>at most 100 (more is refused with `400`). Repeat the parameter:<br/>`?ids=123&ids=456`; the bracketed form `?ids[]=123&ids[]=456` is<br/>accepted too. Blank and repeated values are dropped.<br/>                                                                                           |                                                                                                                                                                                                                                                                                                                                                                     |
| `retries`                                                                                                                                                                                                                                                                                                                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                                                                                                                                                                                                                    | :heavy_minus_sign:                                                                                                                                                                                                                                                                                                                                                  | Configuration to override the default retry behavior of the client.                                                                                                                                                                                                                                                                                                 |                                                                                                                                                                                                                                                                                                                                                                     |

### Response

**[models.GetFilterFieldOptionsResponse](../../models/getfilterfieldoptionsresponse.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.ErrorResponse          | 400, 401, 403, 404, 409       | application/json              |
| errors.RateLimitErrorResponse | 429                           | application/json              |
| errors.ErrorResponse          | 429                           | application/json              |
| errors.ErrorResponse          | 500, 502, 503, 504            | application/json              |
| errors.PipeshubDefaultError   | 4XX, 5XX                      | \*/\*                         |