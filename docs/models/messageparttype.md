# MessagePartType

## Example Usage

```python
from pipeshub_sdk.models import MessagePartType

# Open enum: unrecognized values are captured as UnrecognizedStr
value: MessagePartType = "text"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"text"`
- `"reasoning"`
- `"tool_call"`
- `"sub_agent"`
- `"user_input"`
- `"notice"`
