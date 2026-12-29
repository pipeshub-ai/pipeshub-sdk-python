# AgentUpdateResponseSource

`migration`: version 1 of an agent made before versions (GA-01)

## Example Usage

```python
from pipeshub_sdk.models import AgentUpdateResponseSource

# Open enum: unrecognized values are captured as UnrecognizedStr
value: AgentUpdateResponseSource = "publish"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"publish"`
- `"rollback"`
- `"migration"`
