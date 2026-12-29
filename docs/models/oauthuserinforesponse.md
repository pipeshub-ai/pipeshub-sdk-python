# OAuthUserInfoResponse

OpenID Connect UserInfo Response.
Contains claims about the authenticated user.



## Fields

| Field                                                         | Type                                                          | Required                                                      | Description                                                   |
| ------------------------------------------------------------- | ------------------------------------------------------------- | ------------------------------------------------------------- | ------------------------------------------------------------- |
| `sub`                                                         | *str*                                                         | :heavy_check_mark:                                            | Subject identifier (OpenID Connect Core 5.3.2), the user's ID |
| `user_id`                                                     | *str*                                                         | :heavy_check_mark:                                            | User ID, the same value as `sub`                              |
| `name`                                                        | *Optional[str]*                                               | :heavy_minus_sign:                                            | Full name                                                     |
| `given_name`                                                  | *Optional[str]*                                               | :heavy_minus_sign:                                            | First name                                                    |
| `family_name`                                                 | *Optional[str]*                                               | :heavy_minus_sign:                                            | Last name                                                     |
| `email`                                                       | *Optional[str]*                                               | :heavy_minus_sign:                                            | Email address                                                 |
| `email_verified`                                              | *Optional[bool]*                                              | :heavy_minus_sign:                                            | Whether email has been verified                               |
| `updated_at`                                                  | *Optional[int]*                                               | :heavy_minus_sign:                                            | Last profile update timestamp (Unix epoch)                    |