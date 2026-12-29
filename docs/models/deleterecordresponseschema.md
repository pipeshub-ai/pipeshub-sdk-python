# DeleteRecordResponseSchema

Response returned by DELETE /knowledgeBase/record/{recordId}.


## Fields

| Field                                                            | Type                                                             | Required                                                         | Description                                                      |
| ---------------------------------------------------------------- | ---------------------------------------------------------------- | ---------------------------------------------------------------- | ---------------------------------------------------------------- |
| `success`                                                        | *Literal[True]*                                                  | :heavy_check_mark:                                               | N/A                                                              |
| `message`                                                        | *str*                                                            | :heavy_check_mark:                                               | N/A                                                              |
| `record_id`                                                      | *str*                                                            | :heavy_check_mark:                                               | N/A                                                              |
| `connector`                                                      | *OptionalNullable[str]*                                          | :heavy_minus_sign:                                               | N/A                                                              |
| `timestamp`                                                      | *OptionalNullable[int]*                                          | :heavy_minus_sign:                                               | N/A                                                              |
| `vector_cleanup_pending`                                         | *Optional[bool]*                                                 | :heavy_minus_sign:                                               | The record is deleted, but removing its embeddings is still owed |
| `vector_cleanup_failed_record_ids`                               | List[*str*]                                                      | :heavy_minus_sign:                                               | N/A                                                              |
| `vector_cleanup_failed_virtual_record_ids`                       | List[*str*]                                                      | :heavy_minus_sign:                                               | N/A                                                              |