# GetKnowledgeHubChildNodesSortBy

Field to sort results by. Omitted → default `updatedAt`.
`type` and `origin` list by name where the graph store keeps no such order.
Any other value is answered `400` ("Invalid sort_by: ...").


## Example Usage

```python
from pipeshub_sdk.models import GetKnowledgeHubChildNodesSortBy
value: GetKnowledgeHubChildNodesSortBy = "name"
```


## Values

- `"name"`
- `"createdAt"`
- `"updatedAt"`
- `"size"`
- `"type"`
- `"origin"`
