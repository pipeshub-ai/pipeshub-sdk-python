# ConnectorInstanceListScope

Scope determines visibility and access control for connectors:

- `team` - Available to all users in the organization (admin-only creation)
- `personal` - Private to the creating user only


## Example Usage

```python
from pipeshub_sdk.models import ConnectorInstanceListScope
value: ConnectorInstanceListScope = "team"
```


## Values

- `"team"`
- `"personal"`
