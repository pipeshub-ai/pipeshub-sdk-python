# KnowledgeAccessLimit

The connector's access limit. When it refuses a viewer who is not an
admin, `name` and `displayName` are the connector id and the saved
node titles in `filters` and `filtersParsed` are left out.


## Example Usage

```python
from pipeshub_sdk.models import KnowledgeAccessLimit

# Open enum: unrecognized values are captured as UnrecognizedStr
value: KnowledgeAccessLimit = "CREATOR"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"CREATOR"`
- `"ORG"`
- `"NONE"`
