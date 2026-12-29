# Problem

`not_configured`: no credentials yet. `not_authenticated`: set up but
not signed in. `not_found`: the MCP server was removed.


## Example Usage

```python
from pipeshub_sdk.models import Problem

# Open enum: unrecognized values are captured as UnrecognizedStr
value: Problem = "not_configured"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"not_configured"`
- `"not_authenticated"`
- `"not_found"`
