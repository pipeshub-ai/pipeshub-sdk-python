# Purge

The purge's progress on a deleted user.


## Fields

| Field                                                                          | Type                                                                           | Required                                                                       | Description                                                                    |
| ------------------------------------------------------------------------------ | ------------------------------------------------------------------------------ | ------------------------------------------------------------------------------ | ------------------------------------------------------------------------------ |
| `requested_at`                                                                 | *Optional[float]*                                                              | :heavy_minus_sign:                                                             | When the purge was asked for (epoch ms).                                       |
| `attempts`                                                                     | *Optional[int]*                                                                | :heavy_minus_sign:                                                             | N/A                                                                            |
| `last_error`                                                                   | *Optional[str]*                                                                | :heavy_minus_sign:                                                             | N/A                                                                            |
| `heir_user_id`                                                                 | *Optional[str]*                                                                | :heavy_minus_sign:                                                             | The admin who took over what the deleted user owned; absent when nobody could. |