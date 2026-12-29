# EntitySearchResultType

Kind of entity a search result is, and what `POST /search/entities` can be narrowed to: one of the `EntityType` values, or `person` (a member of the organisation named by records) or `organization` (an external organisation, such as a CRM account).

## Example Usage

```python
from pipeshub_sdk.models import EntitySearchResultType

# Open enum: unrecognized values are captured as UnrecognizedStr
value: EntitySearchResultType = "department"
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
- `"person"`
- `"organization"`
