# Symbol

The smallest function, method or class around the line. Present for code records only.


## Fields

| Field                                                             | Type                                                              | Required                                                          | Description                                                       |
| ----------------------------------------------------------------- | ----------------------------------------------------------------- | ----------------------------------------------------------------- | ----------------------------------------------------------------- |
| `kind`                                                            | *Optional[str]*                                                   | :heavy_minus_sign:                                                | `function`, `method`, `class` and so on.                          |
| `name`                                                            | *Optional[str]*                                                   | :heavy_minus_sign:                                                | Qualified name, for example `method:Cart.compute_order_total_v2`. |
| `signature`                                                       | *Optional[str]*                                                   | :heavy_minus_sign:                                                | N/A                                                               |
| `start_line`                                                      | *Optional[int]*                                                   | :heavy_minus_sign:                                                | N/A                                                               |
| `end_line`                                                        | *Optional[int]*                                                   | :heavy_minus_sign:                                                | N/A                                                               |