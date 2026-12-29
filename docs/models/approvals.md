# Approvals


## Fields

| Field                                                                    | Type                                                                     | Required                                                                 | Description                                                              |
| ------------------------------------------------------------------------ | ------------------------------------------------------------------------ | ------------------------------------------------------------------------ | ------------------------------------------------------------------------ |
| `read`                                                                   | [Optional[models.EngineApprovalLevel]](../models/engineapprovallevel.md) | :heavy_minus_sign:                                                       | Ranked allow < ask < deny; a narrowing may only make a class stricter.   |
| `workspace`                                                              | [Optional[models.EngineApprovalLevel]](../models/engineapprovallevel.md) | :heavy_minus_sign:                                                       | Ranked allow < ask < deny; a narrowing may only make a class stricter.   |
| `write`                                                                  | [Optional[models.EngineApprovalLevel]](../models/engineapprovallevel.md) | :heavy_minus_sign:                                                       | Ranked allow < ask < deny; a narrowing may only make a class stricter.   |
| `execute`                                                                | [Optional[models.EngineApprovalLevel]](../models/engineapprovallevel.md) | :heavy_minus_sign:                                                       | Ranked allow < ask < deny; a narrowing may only make a class stricter.   |