# Coverage

Whether the search covered everything it could have.


## Fields

| Field                                                                            | Type                                                                             | Required                                                                         | Description                                                                      |
| -------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- |
| `complete`                                                                       | *Optional[bool]*                                                                 | :heavy_minus_sign:                                                               | `false` when a time limit, a size limit or a failed source cut the search short. |
| `note`                                                                           | *Optional[str]*                                                                  | :heavy_minus_sign:                                                               | What was missed, in plain words.                                                 |