# KnowledgeHubNodeLastModifiedBy

Who last changed the record. Record rows only; `null` or absent otherwise.


## Fields

| Field                        | Type                         | Required                     | Description                  |
| ---------------------------- | ---------------------------- | ---------------------------- | ---------------------------- |
| `id`                         | *str*                        | :heavy_check_mark:           | User or person node id.      |
| `name`                       | *OptionalNullable[str]*      | :heavy_minus_sign:           | N/A                          |
| `is_current_user`            | *bool*                       | :heavy_check_mark:           | True when the person is you. |