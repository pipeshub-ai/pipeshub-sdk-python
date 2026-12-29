# MailRecord


## Fields

| Field                                               | Type                                                | Required                                            | Description                                         |
| --------------------------------------------------- | --------------------------------------------------- | --------------------------------------------------- | --------------------------------------------------- |
| `id`                                                | *Optional[str]*                                     | :heavy_minus_sign:                                  | The record's id. Absent on some graph databases.    |
| `thread_id`                                         | *Optional[str]*                                     | :heavy_minus_sign:                                  | N/A                                                 |
| `is_parent`                                         | *Optional[bool]*                                    | :heavy_minus_sign:                                  | N/A                                                 |
| `internal_date`                                     | *OptionalNullable[str]*                             | :heavy_minus_sign:                                  | The mailbox's own time for the mail.                |
| `subject`                                           | *OptionalNullable[str]*                             | :heavy_minus_sign:                                  | N/A                                                 |
| `date_`                                             | *OptionalNullable[str]*                             | :heavy_minus_sign:                                  | N/A                                                 |
| `from_`                                             | *OptionalNullable[str]*                             | :heavy_minus_sign:                                  | N/A                                                 |
| `to`                                                | List[*str*]                                         | :heavy_minus_sign:                                  | N/A                                                 |
| `cc`                                                | List[*str*]                                         | :heavy_minus_sign:                                  | N/A                                                 |
| `bcc`                                               | List[*str*]                                         | :heavy_minus_sign:                                  | As in the mailbox copy this record was synced from. |
| `message_id_header`                                 | *OptionalNullable[str]*                             | :heavy_minus_sign:                                  | The mail's `Message-ID` header.                     |
| `history_id`                                        | *OptionalNullable[str]*                             | :heavy_minus_sign:                                  | N/A                                                 |
| `web_url`                                           | *OptionalNullable[str]*                             | :heavy_minus_sign:                                  | N/A                                                 |
| `label_ids`                                         | List[*str*]                                         | :heavy_minus_sign:                                  | N/A                                                 |
| `conversation_index`                                | *OptionalNullable[str]*                             | :heavy_minus_sign:                                  | The thread position Outlook gives a mail.           |