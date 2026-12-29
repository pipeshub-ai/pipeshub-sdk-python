# AgentUpdateResponseStatus

`partial_success`: the edit was saved but publishing it failed; it stays a draft

## Example Usage

```python
from pipeshub_sdk.models import AgentUpdateResponseStatus

# Open enum: unrecognized values are captured as UnrecognizedStr
value: AgentUpdateResponseStatus = "success"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"success"`
- `"partial_success"`
