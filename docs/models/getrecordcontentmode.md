# GetRecordContentMode

`record` (default) reads this record. `thread` reads every record of the Slack or email thread this record belongs to, oldest first. A Slack record in no single thread reads as itself, then the threads its messages started (at most 10). A record that is neither from Slack nor an email, and an email in a thread of more than 500, answer `422`.

## Example Usage

```python
from pipeshub_sdk.models import GetRecordContentMode
value: GetRecordContentMode = "record"
```


## Values

- `"record"`
- `"thread"`
