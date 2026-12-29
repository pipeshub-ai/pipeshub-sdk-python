# StatedDocumentDateVia

How statedDocumentDate was stated: `user` through a person's session or
personal access token, `app` through an app or service token.


## Example Usage

```python
from pipeshub_sdk.models import StatedDocumentDateVia

# Open enum: unrecognized values are captured as UnrecognizedStr
value: StatedDocumentDateVia = "user"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"user"`
- `"app"`
