# PatScopesListResponse

Response body for `GET /personal-access-tokens/scopes` (`listScopes`).
Unlike `GET /oauth-clients/scopes`, this is a **flat array**, not
grouped by category, and leaves out `offline_access` (a PAT gets no
refresh token) and any stock `MCP_SCOPES` scope the instance's
`MCP_SCOPES` leaves out. Like it, it depends on the caller's role.



## Fields

| Field                                                      | Type                                                       | Required                                                   | Description                                                |
| ---------------------------------------------------------- | ---------------------------------------------------------- | ---------------------------------------------------------- | ---------------------------------------------------------- |
| `scopes`                                                   | List[[models.OAuthScopeInfo](../models/oauthscopeinfo.md)] | :heavy_check_mark:                                         | N/A                                                        |