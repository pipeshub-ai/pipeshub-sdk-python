# EntityNeighborsResponseRecord

The one date shown for a record, under the key that says what it is: `modified` (last change in the source), `dated` (the document's own date), `fileModified` (the file's last change) or `uploaded` (when it was added). Absent when the record has no date. The same shape in `POST /search/entities` and `POST /search/entities/neighbors`.


## Fields

| Field                   | Type                    | Required                | Description             | Example                 |
| ----------------------- | ----------------------- | ----------------------- | ----------------------- | ----------------------- |
| `modified`              | *Optional[str]*         | :heavy_minus_sign:      | N/A                     | 2026-04-30              |
| `dated`                 | *Optional[str]*         | :heavy_minus_sign:      | N/A                     | 2026-04-30              |
| `file_modified`         | *Optional[str]*         | :heavy_minus_sign:      | N/A                     | 2026-04-30              |
| `uploaded`              | *Optional[str]*         | :heavy_minus_sign:      | N/A                     | 2026-04-30              |
| `record_id`             | *Optional[str]*         | :heavy_minus_sign:      | N/A                     |                         |
| `record_name`           | *Optional[str]*         | :heavy_minus_sign:      | N/A                     |                         |
| `record_type`           | *Optional[str]*         | :heavy_minus_sign:      | N/A                     |                         |
| `app`                   | *Optional[str]*         | :heavy_minus_sign:      | N/A                     |                         |
| `web_url`               | *OptionalNullable[str]* | :heavy_minus_sign:      | N/A                     |                         |