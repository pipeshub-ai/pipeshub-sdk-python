# ChatCommandInvocation

Run one of the caller's /commands (SLASH1): a skill marked usable as a
command (`GET /skills?invocation=user` lists them). The server expands
it before the turn reaches any executor, so `query` becomes the
expanded text and the conversation records the command, its version
and arguments. When `command` is set, `query` must be empty or the
command as typed (`/name args`). Plain-text clients may instead send
`query` starting with `/name`; text that names none of the caller's
commands is sent as text. Errors carry `error.code`: HTTP 404
`HTTP_COMMAND_NOT_FOUND`; HTTP 400 `HTTP_COMMAND_ARGUMENT_MISSING` or
`HTTP_COMMAND_ARGUMENT_INVALID` (the message names the arguments at fault),
`HTTP_COMMAND_TOO_LONG`,
`HTTP_COMMAND_NOT_APPROVED` (the safety check held the skill back) or
`HTTP_COMMAND_SAVED_BY_AGENT` (it holds text an agent saved, or whose sources aren't known: ask for it
by name in a message instead). HTTP 503 means the command can't
be expanded or its skill can't be checked right now; send it again.



## Fields

| Field                                                    | Type                                                     | Required                                                 | Description                                              |
| -------------------------------------------------------- | -------------------------------------------------------- | -------------------------------------------------------- | -------------------------------------------------------- |
| `name`                                                   | *str*                                                    | :heavy_check_mark:                                       | N/A                                                      |
| `args`                                                   | [Optional[models.Args]](../models/args.md)               | :heavy_minus_sign:                                       | The rest of the line as typed, or each argument by name. |