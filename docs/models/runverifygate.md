# RunVerifyGate

G-05 deterministic checks run when the run says it is done.


## Fields

| Field                                    | Type                                     | Required                                 | Description                              |
| ---------------------------------------- | ---------------------------------------- | ---------------------------------------- | ---------------------------------------- |
| `checks`                                 | List[[models.Check](../models/check.md)] | :heavy_check_mark:                       | N/A                                      |
| `on_fail`                                | [models.OnFail](../models/onfail.md)     | :heavy_check_mark:                       | N/A                                      |
| `max_rounds`                             | *Optional[int]*                          | :heavy_minus_sign:                       | N/A                                      |