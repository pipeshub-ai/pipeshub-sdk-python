# EntityNeighborsRequestEntityType

`entityType` from `POST /search/entities`. A `person` or `organization` result cannot be expanded here (400), nor a `named_entity` while named-entity extraction is off.

## Example Usage

```python
from pipeshub_sdk.models import EntityNeighborsRequestEntityType
value: EntityNeighborsRequestEntityType = "department"
```


## Values

- `"department"`
- `"category"`
- `"subcategory"`
- `"topic"`
- `"language"`
- `"record_group"`
- `"record"`
- `"named_entity"`
