# EntityType

Kind of knowledge-graph entity `POST /search/entities/neighbors` can expand. `person` and `organization` results (`EntitySearchResultType`) cannot be expanded there (400).

## Example Usage

```python
from pipeshub_sdk.models import EntityType

# Open enum: unrecognized values are captured as UnrecognizedStr
value: EntityType = "department"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"department"`
- `"category"`
- `"subcategory"`
- `"topic"`
- `"language"`
- `"record_group"`
- `"record"`
- `"named_entity"`
