# MessagePartTruncatedBy

On the final `text` part (BUDGETEND): the run's work was cut short, and the answer is what it
had gathered. The chat shows a notice. The values are those of `truncatedBy` on `Message`.


## Example Usage

```python
from pipeshub_sdk.models import MessagePartTruncatedBy

# Open enum: unrecognized values are captured as UnrecognizedStr
value: MessagePartTruncatedBy = "budget"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"budget"`
- `"turns"`
- `"time"`
- `"stall"`
- `"provider"`
- `"engine_error"`
- `"secret_blocked"`
