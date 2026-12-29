# Changelog

## 3.0.0

Built for PipesHub [v2.0.0](https://github.com/pipeshub-ai/pipeshub-ai/releases/tag/v2.0.0). Against another PipesHub release the SDK still works, but it logs one warning, and calls that release does not have fail.

### What's new

- **Exact search:** `semantic_search.grep_records` finds an exact string or a regular expression in your records and returns the matching lines.
- **Entity search:** `semantic_search.search_entities` finds people, topics, projects and other entities by name or meaning. `semantic_search.entity_neighbors` returns an entity's records and related entities. It does not take a person or an organization (`400`).
- **Temporary chats:** pass `temporary` when you start a streamed chat, and delete it for good with `conversations.purge_temporary_conversation`.
- **Filters on chat:** limit an answer to records created or modified between two dates with `created_after`, `created_before`, `modified_after` and `modified_before`.
- **Uploads:** `knowledge_base.get_upload_readiness` says whether an upload would be accepted before you send any file.
- **Connectors:** `connector_instances.get_connector_deletion_status` reports how far a connector's removal has got.
- **Personal access tokens:** `personal_access_tokens.update_personal_access_token_knowledge_limit` changes what one of your own tokens can see.
- **Paging:** `connector.navigate_knowledge_graph` accepts a `cursor`, which pages past the limit on page numbers.

### Fixes

- **Streamed answers no longer time out after 5 s.** Operations sent through the HTTP clients `Pipeshub()` creates now wait for as long as the server keeps a response open. Before, httpx's 5 s default made `stream_chat` and the other streams fail with `httpx.ReadTimeout` when the model took longer than that to start answering. Connecting still times out after 30 s, and sending the request after 5 s. The OAuth token request keeps a 5 s read timeout. A client you pass in keeps its own timeout, and so does any `timeout_ms`.
- **Request ids:** the id the SDK sends with each request no longer contains your user id. `request_id` on the error holds the id to quote when you report a failure.

### Breaking changes and how to fix them

#### Chat and agents need a token that belongs to a person

A chat or agent call made with an app's own `client_credentials` token now gets a `403`. Use a [personal access token](https://docs.pipeshub.com/developer/personal-access-tokens), or an OAuth token a person signed in for. Search still works with it.

#### Personal access tokens always expire

`personal_access_tokens.create_personal_access_token` no longer accepts `"never"` for `expiry_days`. Use `7`, `30`, `90` or `365`. Tokens you already have keep their expiry.

#### Connector credentials need a signed-in session

These calls now answer `403` to a personal access token or an OAuth access token. Use the PipesHub app, or the access token you get by signing in with `user_account.authenticate`.

- `o_auth_configuration.create_o_auth_config`, `o_auth_configuration.update_o_auth_config` and `o_auth_configuration.delete_o_auth_config`
- `connector_configuration.update_connector_auth_config`

Three more calls still work with a token, but accept only these fields from it. Any other field, such as `base_url` or `oauth_config_id`, gets a `403`:

- `connector_instances.create_connector_instance`: `connector_type`, `instance_name`, `scope`, `auth_type`, and in `config` only `sync`, `filters` and an empty `auth`
- `connector_configuration.update_connector_config`: `sync` and `filters`
- `connector_registry.test_connector_connection`: `connector_id`, `auth_type` and an empty `auth`, which tests the saved credentials

The password calls in `user_account` and the changes in `organization_auth_config` need a signed-in session too.

#### Stored secrets come back hidden

These calls used to give an administrator the stored client secret or key. They now return a placeholder (`••••••••`, or `****************` for web search):

- `o_auth_configuration.list_o_auth_configs_by_type` and `o_auth_configuration.get_o_auth_config`
- `web_search.get_web_search_providers`

To read the real value, send the access token of a signed-in administrator and set `reveal` to `"true"`. A personal access token or an OAuth access token can't do this. If your server sets `HIDE_SECRET_CONFIG=false`, the first two calls return the real value as before; `web_search.get_web_search_providers` does so only for a signed-in administrator.

#### Deleting from a collection is permanent

A collection has no trash any more, even if your server had it turned on in Labs. Keep your own copy of anything you may need again.

- `knowledge_base.delete_record` and `knowledge_base.delete_folder` delete for good. `delete_record` no longer returns `soft_deleted` and `batch_id`.
- `knowledge_base.list_trash` and `knowledge_base.restore_record` always answer `403`.
- `knowledge_base.restore_records` answers `200`, with `code: 403` for every id.

#### Some errors have another status

| Call | Before | Now |
|---|---|---|
| `user_account.reset_password` with a wrong current password | `401` | `400` |
| `connector.get_record_content` of a record that does not exist | `403` | `404` |
| Archiving what is already archived, or unarchiving what is not (conversations, agent conversations, searches) | `400` | `409` |
| `o_auth_apps.suspend_o_auth_app` on a suspended app, `o_auth_apps.activate_o_auth_app` on an active one | `400` | `409` |

#### A chat that fails now raises an error

`conversations.create_conversation`, `conversations.add_message`, `agents.create_agent_conversation` and `agents.add_agent_conversation_message` used to return a normal result when the model failed partway. They now fail with that error's status, for example `429` for a rate limit. Handle the error instead of checking the answer for `"Error"`.

#### Some fields can be empty, and some are gone

- The name, type and connector of a source in a message's `applied_filters`, and the record name in a citation's metadata, can be missing. Check them before you use them.
- `open_id_connect.oauth_user_info` no longer returns `picture`.

#### Some arguments are stricter

- `connector.navigate_knowledge_graph` refuses a `page` above 50 with `400`. To read further, send the `pagination.next_cursor` of the last answer as `cursor`.
- `agents.stream_agent_conversation` and `agents.create_agent_conversation` refuse a `project_id` with `403`: a chat with an agent can't be in a project. Start an assistant chat in the project instead.
- A `run_id` can be used once. The same one sent again within an hour gets a `409`.
- `include_retrieval_context` works only for an organization admin or a service account. For anyone else it is ignored.
- `conversations.regenerate_answer` accepts only `agent`, `internal_search` or `web_search` as `chat_mode`.
- When you create or configure a connector with filters, `sync` and `indexing` each need `values`.

## 1.7.0

Compatible with PipesHub [v0.9.1](https://github.com/pipeshub-ai/pipeshub-ai/releases/tag/v0.9.1). This version is generated from the PipesHub v0.9.1 API spec. The changes for all three SDKs are also in the [PipesHub changelog](https://github.com/pipeshub-ai/pipeshub-ai/blob/main/changelog/0.9.0.md#sdks--170-typescript-python-go).

> **1.7.0 is a minor version, but it contains breaking changes.** Read the list below before you upgrade.

### What's new

- **Projects:** a new `projects` namespace. You can create, list, get, update, delete, archive, unarchive, pin and unpin projects. You can also manage project members, the project knowledge base, and a project's conversations. `conversations.set_conversation_project`, `conversations.set_conversation_project_visibility`, `projects.set_agent_conversation_project` and `projects.set_agent_conversation_project_visibility` move a conversation into a project and set its visibility.
- **Non-streaming chat:** `conversations.create_conversation`, `conversations.add_message`, `agents.create_agent_conversation` and `agents.add_agent_conversation_message` return the finished answer as JSON.
- **Stop a running answer:** `conversations.cancel_conversation_stream` and `agents.cancel_agent_conversation_stream`.
- **Examples:** `examples/` has updated agent conversation and conversation samples.

### Fixes

- **Conversation streams:** `data` on `ConversationStreamSSEEvent` and `ConversationMessageStreamSSEEvent` is typed `Any`, as on the other stream models. The SDK decodes each event's JSON before validation, so the old `str` type rejected those events.

### Breaking changes and how to fix them

#### Renaming a conversation no longer returns `messages`

Get the messages with a second call.

```python
sdk.conversations.update_conversation_title(conversation_id=cid, title=title)
msgs = sdk.conversations.get_conversation_by_id(conversation_id=cid).conversation.messages
```

#### Delete agent conversation: `conversation` can be empty

This matters only for type checkers. Check the type before you read the conversation.

```python
c = res.conversation
if isinstance(c, models.StoredAgentConversation): print(c.id)
```

#### Some type names changed

Use the new name. The data inside is the same.

| Old name | New name |
|---|---|
| `Meta` | `MessageFeedbackUpdateResponseMeta` |
| `ModelInfo` | `ConversationListItemModelInfo` |
| `IsArchived` | `ListAgentConversationsIsArchived` |
| `MessageMessageType` | `MessageMessageType1` |
| `GetConversationByIDMessageMessageType` | `MessageMessageType2` |

```python
# ❌ from pipeshub_sdk.models import ModelInfo
# ✅
from pipeshub_sdk.models import ConversationListItemModelInfo
```

The `UpdateConversationTitle*` message types are removed, because renaming a conversation no longer returns messages.

#### Two errors have a new error class

A `500` from `knowledge_base.upload_records` is now an `ErrorResponse`. A `410` from `user_account.authenticate` is now the default `PipeshubError` instead of an `ErrorResponse`. Catch the parent error class, and check the status code.

```python
from pipeshub_sdk import errors

try: ...
except errors.PipeshubError as e:
    if e.status_code == 500: ...
```

#### A citation can have two shapes

This matters only for type checkers. A message citation is now a `CitationReference` or a `PopulatedCitationReference`. Check with `isinstance(c, models.CitationReference)`.

### Behavior notes (not breaking)

- **Login on 22 endpoints** (OAuth apps, access tokens, user info, org auth config, reset password): these calls send only the user token. If you set up only an app token, add a user token.
  ```python
  sdk = Pipeshub(security=models.Security(bearer_auth=user_token))
  ```
