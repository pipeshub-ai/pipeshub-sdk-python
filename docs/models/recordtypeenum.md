# RecordTypeEnum

Type of content. Mirrors the backend `RecordType` enum
(`backend/python/app/models/entities.py`); connector-sourced records
may use any of the connector-specific types below.
- FILE: Uploaded or synced documents (PDF, DOCX, etc.)
- DRIVE: Drive/folder container (Google Drive, OneDrive, etc.)
- WEBPAGE: Web pages crawled or bookmarked
- DATABASE: Database object (e.g. Notion database)
- DATASOURCE: Data source object
- MESSAGE: Chat/messaging content (Slack, Teams)
- MAIL: Email messages (Gmail, Outlook)
- GROUP_MAIL: Group/shared mailbox email messages
- TICKET: Support/issue tickets (Jira, ServiceNow)
- COMMENT: Comments from collaboration tools
- INLINE_COMMENT: Inline comments anchored to content (e.g. Confluence)
- CONFLUENCE_PAGE: Confluence page
- CONFLUENCE_BLOGPOST: Confluence blog post
- SHAREPOINT_PAGE: SharePoint page
- SHAREPOINT_LIST: SharePoint list
- SHAREPOINT_LIST_ITEM: SharePoint list item
- SHAREPOINT_DOCUMENT_LIBRARY: SharePoint document library
- LINK: Web link / bookmark
- PROJECT: Project entity (e.g. Jira project)
- RELEASE: A release (Jira version, GitHub or GitLab milestone)
- ITERATION: An iteration (Jira sprint, GitLab iteration, Linear cycle)
- PULL_REQUEST: Source-control pull request
- MEETING: Meeting record (e.g. Zoom)
- PRODUCT: Product entity (CRM)
- DEAL: Deal/opportunity entity (CRM)
- CASE: Case entity (CRM/support)
- TASK: Task entity
- ARTIFACT: Generated/derived artifact
- CODE_FILE: Source-code file
- SQL_TABLE: SQL table object
- SQL_VIEW: SQL view object
- OTHERS: Miscellaneous content types


## Example Usage

```python
from pipeshub_sdk.models import RecordTypeEnum

# Open enum: unrecognized values are captured as UnrecognizedStr
value: RecordTypeEnum = "FILE"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"FILE"`
- `"DRIVE"`
- `"WEBPAGE"`
- `"DATABASE"`
- `"DATASOURCE"`
- `"MESSAGE"`
- `"MAIL"`
- `"GROUP_MAIL"`
- `"TICKET"`
- `"COMMENT"`
- `"INLINE_COMMENT"`
- `"CONFLUENCE_PAGE"`
- `"CONFLUENCE_BLOGPOST"`
- `"SHAREPOINT_PAGE"`
- `"SHAREPOINT_LIST"`
- `"SHAREPOINT_LIST_ITEM"`
- `"SHAREPOINT_DOCUMENT_LIBRARY"`
- `"LINK"`
- `"PROJECT"`
- `"RELEASE"`
- `"ITERATION"`
- `"PULL_REQUEST"`
- `"MEETING"`
- `"PRODUCT"`
- `"DEAL"`
- `"CASE"`
- `"TASK"`
- `"ARTIFACT"`
- `"CODE_FILE"`
- `"SQL_TABLE"`
- `"SQL_VIEW"`
- `"OTHERS"`
