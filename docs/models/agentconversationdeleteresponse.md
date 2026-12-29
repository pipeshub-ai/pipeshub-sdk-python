# AgentConversationDeleteResponse

Envelope returned by `DELETE /agents/{agentKey}/conversations/{conversationId}`.
A conversation that does not exist, belongs to a different agent, or was
already deleted is a `404`.
`conversation` is null when another request deleted it while this one was running.



## Fields

| Field                                                        | Type                                                         | Required                                                     | Description                                                  |
| ------------------------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ |
| `message`                                                    | [models.MessageEnum](../models/messageenum.md)               | :heavy_check_mark:                                           | N/A                                                          |
| `conversation`                                               | [Nullable[models.Conversation1]](../models/conversation1.md) | :heavy_check_mark:                                           | N/A                                                          |