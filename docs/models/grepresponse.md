# GrepResponse

Result of `POST /search/grep`.


## Fields

| Field                                                | Type                                                 | Required                                             | Description                                          | Example                                              |
| ---------------------------------------------------- | ---------------------------------------------------- | ---------------------------------------------------- | ---------------------------------------------------- | ---------------------------------------------------- |
| `status`                                             | *Optional[str]*                                      | :heavy_minus_sign:                                   | N/A                                                  | success                                              |
| `pattern`                                            | *Optional[str]*                                      | :heavy_minus_sign:                                   | N/A                                                  |                                                      |
| `regex`                                              | *Optional[bool]*                                     | :heavy_minus_sign:                                   | N/A                                                  |                                                      |
| `total_records`                                      | *Optional[int]*                                      | :heavy_minus_sign:                                   | N/A                                                  |                                                      |
| `records`                                            | List[[models.GrepRecord](../models/greprecord.md)]   | :heavy_minus_sign:                                   | N/A                                                  |                                                      |
| `coverage`                                           | [Optional[models.Coverage]](../models/coverage.md)   | :heavy_minus_sign:                                   | Whether the search covered everything it could have. |                                                      |