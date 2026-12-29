# ConversationScheduleOrigin

ADR-SCH-02: the schedule whose firing made this conversation (a classic chat turn run as the schedule's owner). Absent on every other conversation.


## Fields

| Field                                                                                | Type                                                                                 | Required                                                                             | Description                                                                          |
| ------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------ |
| `kind`                                                                               | [models.ConversationScheduleOriginKind](../models/conversationscheduleoriginkind.md) | :heavy_check_mark:                                                                   | N/A                                                                                  |
| `schedule_id`                                                                        | *str*                                                                                | :heavy_check_mark:                                                                   | N/A                                                                                  |
| `firing_id`                                                                          | *str*                                                                                | :heavy_check_mark:                                                                   | N/A                                                                                  |
| `schedule_name`                                                                      | *str*                                                                                | :heavy_check_mark:                                                                   | The schedule's name when it fired (the conversation is named after it)               |