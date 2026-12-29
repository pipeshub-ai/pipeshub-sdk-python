# Retry

Set when a step of the removal failed and is being retried automatically; `null` otherwise.


## Fields

| Field                                                | Type                                                 | Required                                             | Description                                          |
| ---------------------------------------------------- | ---------------------------------------------------- | ---------------------------------------------------- | ---------------------------------------------------- |
| `attempts`                                           | *int*                                                | :heavy_check_mark:                                   | How many attempts have failed.                       |
| `next_attempt_at`                                    | *Nullable[int]*                                      | :heavy_check_mark:                                   | When the next attempt is due, in epoch milliseconds. |