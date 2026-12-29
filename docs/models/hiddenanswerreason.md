# HiddenAnswerReason

`no_longer_accessible`: a record the answer used can no longer be read
by the reader. `deleted`: a source it used was deleted; on the
reader's own answer, nothing else hides it. A source that only the question names (a file, or a
picked source) gives `no_longer_accessible`, whether it is missing or not accessible.
On the reader's own answer in an agent's or a project's chat, a picked
source counts only when the question names it with an @ mention.
`access_check_unavailable`: access could not be confirmed; try again.
`sources_not_known`: the answer used something
whose readers can't be determined (a connector or MCP tool's result,
or code), so at most the person who asked can read it; trying again
changes nothing. On the reader's own tool card it is said of someone
else's answer in the same turn. In a shared chat, someone else's answer, judged
by its label, gives one class of reason and never which source, tool,
agent or earlier answer it was: `no_access`, it used something the
reader can't open (also an earlier answer hidden from them, or a label
that can't be relied on); `personal`, it was made with its asker's own
access (a tool, server or skill on their sign-in); `agent`, it used an
agent the reader can't use; `stopped`, its asker stopped it before
anything recorded what it used; `deleted`, every source it used itself that
the reader can't open was deleted (an earlier answer it built on may be
hidden from them too). On the reader's own answer `deleted` is
said only when nothing else hides it.


## Example Usage

```python
from pipeshub_sdk.models import HiddenAnswerReason

# Open enum: unrecognized values are captured as UnrecognizedStr
value: HiddenAnswerReason = "no_longer_accessible"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"no_longer_accessible"`
- `"no_access"`
- `"access_check_unavailable"`
- `"sources_not_known"`
- `"personal"`
- `"agent"`
- `"deleted"`
- `"stopped"`
