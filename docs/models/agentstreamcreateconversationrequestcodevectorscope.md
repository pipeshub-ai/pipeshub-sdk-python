# AgentStreamCreateConversationRequestCodeVectorScope

Experiment, for measuring retrieval on source code. `units` (the default, also when left out) searches every point an indexed code file has: one per function or class, plus the file's summary. `summary` searches a code file by its summary alone; the symbols inside it are not matched. Other records are searched the same either way, and what you may read does not change: the option only narrows the search. It applies to the semantic search, not to keyword (grep) or knowledge-graph results. In chat, `summary` runs the turn on the legacy chat loop, so it does not take the durable chat path; `units` and leaving it out route the turn as before. Until the code files already indexed have been prepared for it (a one-time job the indexing service runs after an upgrade), `summary` is refused rather than answered in part: `/search` and `/retrieve` and the non-streaming chat routes answer 422 with a message, and a chat stream ends with an error frame whose `code` is `code_vector_scope_not_ready`. Search without the option meanwhile. Text points of a code file written before block types were recorded are also left out of a `summary` search. Indexing the record again does not bring them back, because a block whose content is unchanged keeps its points: they come back only if that record's points are deleted before it is indexed again, or if the deployment keeps the old copy served while a re-index writes a new one (`INDEXING_KEEP_OLD_COPY`), which writes every point afresh.

## Example Usage

```python
from pipeshub_sdk.models import AgentStreamCreateConversationRequestCodeVectorScope
value: AgentStreamCreateConversationRequestCodeVectorScope = "units"
```


## Values

- `"units"`
- `"summary"`
