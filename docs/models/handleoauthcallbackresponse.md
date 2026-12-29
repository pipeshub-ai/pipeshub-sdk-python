# HandleOAuthCallbackResponse

The code was exchanged and the connector is signed in (`success` is true).


## Fields

| Field                                                         | Type                                                          | Required                                                      | Description                                                   | Example                                                       |
| ------------------------------------------------------------- | ------------------------------------------------------------- | ------------------------------------------------------------- | ------------------------------------------------------------- | ------------------------------------------------------------- |
| `success`                                                     | *bool*                                                        | :heavy_check_mark:                                            | Whether tokens were stored and the connector is authenticated |                                                               |
| `redirect_url`                                                | *Optional[str]*                                               | :heavy_minus_sign:                                            | Where the web app would send the user next                    | https://pipeshub.mycompany.com/workspace/connectors/c1        |