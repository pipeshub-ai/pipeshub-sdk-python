# GetConversationByIDQueryParamSortOrder

Accepted, and returned in the response's `filters`, but it does not
change the order of the page: `createdAt` keeps the stored order
whichever direction is asked for, and `messageType` and `content`
sort ascending.


## Example Usage

```python
from pipeshub_sdk.models import GetConversationByIDQueryParamSortOrder
value: GetConversationByIDQueryParamSortOrder = "asc"
```


## Values

- `"asc"`
- `"desc"`
