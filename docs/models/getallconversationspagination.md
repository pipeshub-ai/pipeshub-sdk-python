# GetAllConversationsPagination


## Fields

| Field                                                           | Type                                                            | Required                                                        | Description                                                     |
| --------------------------------------------------------------- | --------------------------------------------------------------- | --------------------------------------------------------------- | --------------------------------------------------------------- |
| `page`                                                          | *Optional[int]*                                                 | :heavy_minus_sign:                                              | N/A                                                             |
| `limit`                                                         | *Optional[int]*                                                 | :heavy_minus_sign:                                              | N/A                                                             |
| `total_count`                                                   | *Optional[int]*                                                 | :heavy_minus_sign:                                              | Matches, counted up to 1,000. `hasNextPage` is exact past that. |
| `total_pages`                                                   | *Optional[int]*                                                 | :heavy_minus_sign:                                              | N/A                                                             |
| `has_next_page`                                                 | *Optional[bool]*                                                | :heavy_minus_sign:                                              | N/A                                                             |
| `has_prev_page`                                                 | *Optional[bool]*                                                | :heavy_minus_sign:                                              | N/A                                                             |