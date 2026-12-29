# PersistedSemanticSearchCitationMetadataAuthor2

Added when the conversation is read, for the viewer and only for a record they can read; never stored. Who wrote the record (an AUTHORED_BY person). Null when none is recorded; absent when it could not be read.


## Fields

| Field                                         | Type                                          | Required                                      | Description                                   |
| --------------------------------------------- | --------------------------------------------- | --------------------------------------------- | --------------------------------------------- |
| `id`                                          | *str*                                         | :heavy_check_mark:                            | N/A                                           |
| `name`                                        | *str*                                         | :heavy_check_mark:                            | N/A                                           |
| `is_current_user`                             | *bool*                                        | :heavy_check_mark:                            | True only when this is the reader's own user. |