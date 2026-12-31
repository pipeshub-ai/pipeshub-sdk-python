# ConnectorInstanceAccessLimit

Set when only some people may open the connector: CREATOR its creator,
ORG the members of its organization, NONE nobody. A member is never listed a limited
connector its limit refuses; an admin sees every one with this field.


## Example Usage

```python
from pipeshub_sdk.models import ConnectorInstanceAccessLimit

# Open enum: unrecognized values are captured as UnrecognizedStr
value: ConnectorInstanceAccessLimit = "CREATOR"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"CREATOR"`
- `"ORG"`
- `"NONE"`
