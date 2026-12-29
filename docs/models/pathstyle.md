# PathStyle

Folder path fields only. `windows` (file shares): `\` and `/` both separate folders and names match whatever their case. `posix` (object stores): names are matched as stored. Absent on other fields.

## Example Usage

```python
from pipeshub_sdk.models import PathStyle

# Open enum: unrecognized values are captured as UnrecognizedStr
value: PathStyle = "posix"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"posix"`
- `"windows"`
