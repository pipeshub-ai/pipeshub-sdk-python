# GetArchivedConversationsConversationRole

Computed per request. The requester's role: `owner`; a `write`
share is `collaborator`, a `read` share (or no share, such as a
project member) is `viewer`.


## Example Usage

```python
from pipeshub_sdk.models import GetArchivedConversationsConversationRole

# Open enum: unrecognized values are captured as UnrecognizedStr
value: GetArchivedConversationsConversationRole = "owner"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"owner"`
- `"collaborator"`
- `"viewer"`
