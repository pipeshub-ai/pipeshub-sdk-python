# AgentConversationDetailMessageTruncatedBy

Set on an answer whose run was cut short (BUDGETEND) and answered from what it had gathered:
the spending limit (`budget`), the turn limit (`turns`) or the working time (`time`) ran out,
its steps repeated without progress (`stall`), a model provider stayed unavailable
(`provider`), the coding engine ended on an error of its own (`engine_error`), or a model
request was blocked because it looked like it carried a secret (`secret_blocked`). The web
app and the Slack bot show a notice with the answer.


## Example Usage

```python
from pipeshub_sdk.models import AgentConversationDetailMessageTruncatedBy

# Open enum: unrecognized values are captured as UnrecognizedStr
value: AgentConversationDetailMessageTruncatedBy = "budget"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"budget"`
- `"turns"`
- `"time"`
- `"stall"`
- `"provider"`
- `"engine_error"`
- `"secret_blocked"`
