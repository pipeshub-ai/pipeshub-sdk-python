# ExpiryDays

Token lifetime in days. Defaults to `30` if omitted. Any other
value, including `"never"`, `null` and the string `"30"`, is a
`400` validation error. Tokens created earlier keep the
expiry they were issued with.


## Example Usage

```python
from pipeshub_sdk.models import ExpiryDays
value: ExpiryDays = 7
```


## Values

- `7`
- `30`
- `90`
- `365`
