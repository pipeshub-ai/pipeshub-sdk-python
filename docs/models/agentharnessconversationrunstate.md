# AgentHarnessConversationRunState

ADR-UI-01 D2 (contract `conversation-run-state.schema.json`): a durable conversation's run state on the
caller's list. `runState`: `working` while any run of it runs, `needs_you` while one of the caller's own
runs or jobs in it waits on them (`needsYou`); `finishedUnseen`: one of the caller's runs ended after their
`seenUpTo` mark (`PUT …/seen`). A conversation never marked has nothing unseen.



## Fields

| Field                                                | Type                                                 | Required                                             | Description                                          |
| ---------------------------------------------------- | ---------------------------------------------------- | ---------------------------------------------------- | ---------------------------------------------------- |
| `active_run`                                         | [Nullable[models.ActiveRun]](../models/activerun.md) | :heavy_check_mark:                                   | N/A                                                  |
| `run_state`                                          | [Nullable[models.RunState]](../models/runstate.md)   | :heavy_check_mark:                                   | N/A                                                  |
| `needs_you`                                          | *bool*                                               | :heavy_check_mark:                                   | N/A                                                  |
| `finished_unseen`                                    | *bool*                                               | :heavy_check_mark:                                   | N/A                                                  |
| `seen_up_to`                                         | *Nullable[int]*                                      | :heavy_check_mark:                                   | When the caller last opened it (epoch ms)            |