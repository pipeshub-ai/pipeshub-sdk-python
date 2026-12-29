# LastSyncOutcome

How the last sync run ended. `partial`: the sync ran to the end, but could not read all of the source or could not remove what is gone there.

## Example Usage

```python
from pipeshub_sdk.models import LastSyncOutcome

# Open enum: unrecognized values are captured as UnrecognizedStr
value: LastSyncOutcome = "succeeded"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"succeeded"`
- `"partial"`
- `"failed"`
- `"stopped"`
- `"skipped"`
