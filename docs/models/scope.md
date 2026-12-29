# Scope

An action's instance: the organization's (`org`), or one person's
own (`personal`, only they can connect it); `userCanConnect` says
whether the requester can.
`unknown` when its owner could not be read: nobody is offered
Connect. MCP servers always read `org`. An answer saved before
scopes has none.


## Example Usage

```python
from pipeshub_sdk.models import Scope

# Open enum: unrecognized values are captured as UnrecognizedStr
value: Scope = "org"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"org"`
- `"personal"`
- `"unknown"`
