# ToggleConnectorResponse

The connector is in the requested state


## Fields

| Field                                                       | Type                                                        | Required                                                    | Description                                                 |
| ----------------------------------------------------------- | ----------------------------------------------------------- | ----------------------------------------------------------- | ----------------------------------------------------------- |
| `success`                                                   | *bool*                                                      | :heavy_check_mark:                                          | N/A                                                         |
| `enabled`                                                   | *Optional[bool]*                                            | :heavy_minus_sign:                                          | The state sync or agent use is in now                       |
| `changed`                                                   | *Optional[bool]*                                            | :heavy_minus_sign:                                          | False when the connector was already in the requested state |
| `message`                                                   | *Optional[str]*                                             | :heavy_minus_sign:                                          | N/A                                                         |