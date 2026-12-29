# ConversationRole

Computed per request. The requester's role: `owner`; a `write`
share is `collaborator`, a `read` share (or no share, such as a
project member) is `viewer`.


## Example Usage

```python
from pipeshub_sdk.models import ConversationRole

# Open enum: unrecognized values are captured as UnrecognizedStr
value: ConversationRole = "owner"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"owner"`
- `"collaborator"`
- `"viewer"`
