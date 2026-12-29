# Version

The version this save published; null for a draft save or a failed publish


## Fields

| Field                                                                      | Type                                                                       | Required                                                                   | Description                                                                |
| -------------------------------------------------------------------------- | -------------------------------------------------------------------------- | -------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| `agent_key`                                                                | *str*                                                                      | :heavy_check_mark:                                                         | N/A                                                                        |
| `version`                                                                  | *int*                                                                      | :heavy_check_mark:                                                         | N/A                                                                        |
| `digest`                                                                   | *str*                                                                      | :heavy_check_mark:                                                         | Digest of the definition it froze                                          |
| `source`                                                                   | [models.AgentUpdateResponseSource](../models/agentupdateresponsesource.md) | :heavy_check_mark:                                                         | `migration`: version 1 of an agent made before versions (GA-01)            |
| `published_by`                                                             | *Nullable[str]*                                                            | :heavy_check_mark:                                                         | The user who published it; null for the migration                          |
| `published_at_timestamp`                                                   | *int*                                                                      | :heavy_check_mark:                                                         | Epoch milliseconds                                                         |
| `rolled_back_from`                                                         | *Nullable[int]*                                                            | :heavy_check_mark:                                                         | The older version a rollback published again                               |
| `note`                                                                     | *Nullable[str]*                                                            | :heavy_check_mark:                                                         | N/A                                                                        |