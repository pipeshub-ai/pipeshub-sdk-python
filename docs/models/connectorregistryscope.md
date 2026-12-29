# ConnectorRegistryScope

Scope determines visibility and access control for connectors:

- `team` - Available to all users in the organization (admin-only creation)
- `personal` - Private to the creating user only


## Example Usage

```python
from pipeshub_sdk.models import ConnectorRegistryScope
value: ConnectorRegistryScope = "team"
```


## Values

- `"team"`
- `"personal"`
