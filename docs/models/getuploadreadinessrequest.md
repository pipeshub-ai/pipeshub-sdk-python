# GetUploadReadinessRequest


## Fields

| Field                                                                          | Type                                                                           | Required                                                                       | Description                                                                    |
| ------------------------------------------------------------------------------ | ------------------------------------------------------------------------------ | ------------------------------------------------------------------------------ | ------------------------------------------------------------------------------ |
| `kind`                                                                         | [Optional[models.GetUploadReadinessKind]](../models/getuploadreadinesskind.md) | :heavy_minus_sign:                                                             | N/A                                                                            |
| `name`                                                                         | List[*str*]                                                                    | :heavy_minus_sign:                                                             | A file name already chosen. Repeat it for each file; at most 1000 are read.    |