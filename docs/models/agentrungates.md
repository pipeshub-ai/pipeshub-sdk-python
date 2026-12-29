# AgentRunGates

WP-31 D: the agent's own run gates ("Safety and checks" in its builder), held to every run of it and versioned
with it. `planApproval` and `verify` as a turn's `TurnRunGates` take them; a dry run is a per-turn choice and
is refused here (400 `GATES_DRY_RUN`), as is any other value that does not read as gates (400
`GATES_INVALID`). Admission merges them with a turn's own: a gate only narrows, so a turn can add one but
never drop the agent's. An agent with gates is not run on today's loop (409 `HTTP_AGENT_HARNESS_GATES_NEED_RUNTIME`). An empty
object or null clears them.



## Fields

| Field                                                                                | Type                                                                                 | Required                                                                             | Description                                                                          |
| ------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------ |
| `plan_approval`                                                                      | [Optional[models.AgentRunGatesPlanApproval]](../models/agentrungatesplanapproval.md) | :heavy_minus_sign:                                                                   | N/A                                                                                  |
| `verify`                                                                             | [Optional[models.RunVerifyGate]](../models/runverifygate.md)                         | :heavy_minus_sign:                                                                   | G-05 deterministic checks run when the run says it is done.                          |