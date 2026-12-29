# TurnRunGates

G-03..G-05: run gates for this turn, enforced by the agent harness where the thing they govern happens, never
by the prompt. `dryRun`: reads run; every write, send, delete or other outside effect is recorded as what the
run would have done and never made. `planApproval`: nothing but reads runs until a person approves the plan the
run submits; a declined plan ends the run. `verify`: deterministic checks (a workspace file exists and opens,
a JSON file matches a schema, every citation's quoted text is in its source, a command such as the tests exits
0) run when the run says it is done; the run's timeline reads `verified` or `unverified` with reasons. A gate
only narrows what a run may do, so any sender may ask for one. A gated turn the harness does not serve is
refused (409 `HTTP_AGENT_HARNESS_GATES_NEED_RUNTIME`), never run ungated on today's loop. Gates on a turn of an agent's
conversation hold its helpers too (a dry run's sub-agents are dry runs). WP-64: a message that answers a question
from a gated run is held to that run's gates; when today's loop would serve it (the agent runtime turned off
for the workspace, a body the harness cannot take, admission unavailable) it is refused with 409
`HTTP_AGENT_HARNESS_GATES_NEED_RUNTIME` ("This agent's safety settings need the agent runtime, which is turned
off for this workspace. Ask an admin to turn it on."), or 503 `HTTP_AGENT_HARNESS_RUN_CONFIG_UNAVAILABLE`
when that cannot be checked. A gated agent is refused the same way by today's loop itself.



## Fields

| Field                                                                              | Type                                                                               | Required                                                                           | Description                                                                        |
| ---------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------- |
| `dry_run`                                                                          | *Optional[Literal[True]]*                                                          | :heavy_minus_sign:                                                                 | N/A                                                                                |
| `plan_approval`                                                                    | [Optional[models.TurnRunGatesPlanApproval]](../models/turnrungatesplanapproval.md) | :heavy_minus_sign:                                                                 | N/A                                                                                |
| `verify`                                                                           | [Optional[models.RunVerifyGate]](../models/runverifygate.md)                       | :heavy_minus_sign:                                                                 | G-05 deterministic checks run when the run says it is done.                        |