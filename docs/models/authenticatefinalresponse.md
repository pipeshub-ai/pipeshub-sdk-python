# AuthenticateFinalResponse

All authentication steps complete. The access token is in the body; the refresh token is
in the body (`refreshToken`) unless the request sent `x-pipeshub-session: cookie`, in which
case it is set as the HttpOnly session cookie and the body says `session: cookie` instead.



## Fields

| Field                                                                            | Type                                                                             | Required                                                                         | Description                                                                      | Example                                                                          |
| -------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- |
| `message`                                                                        | *str*                                                                            | :heavy_check_mark:                                                               | Success message                                                                  | Fully authenticated                                                              |
| `access_token`                                                                   | *str*                                                                            | :heavy_check_mark:                                                               | JWT access token (1 hour expiry)                                                 |                                                                                  |
| `refresh_token`                                                                  | *Optional[str]*                                                                  | :heavy_minus_sign:                                                               | JWT refresh token (7 days expiry). Absent when it was set as the session cookie. |                                                                                  |
| `session`                                                                        | [Optional[models.Session]](../models/session.md)                                 | :heavy_minus_sign:                                                               | Present when the refresh token was set as the `sessionCookie` cookie.            |                                                                                  |