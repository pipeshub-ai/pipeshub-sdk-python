# AgentConversationListItemRole

The caller's role in the conversation, read from its owner and shares.

## Example Usage

```python
from pipeshub_sdk.models import AgentConversationListItemRole

# Open enum: unrecognized values are captured as UnrecognizedStr
value: AgentConversationListItemRole = "owner"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"owner"`
- `"collaborator"`
- `"viewer"`
