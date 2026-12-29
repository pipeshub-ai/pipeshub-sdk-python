# UpdatePersonalAccessTokenKnowledgeLimitRequest


## Fields

| Field                                                                                | Type                                                                                 | Required                                                                             | Description                                                                          |
| ------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------ |
| `token_id`                                                                           | *str*                                                                                | :heavy_check_mark:                                                                   | Personal access token ID                                                             |
| `body`                                                                               | [models.UpdatePatKnowledgeLimitRequest](../models/updatepatknowledgelimitrequest.md) | :heavy_check_mark:                                                                   | The token's new knowledge limit, or null for everything you can see                  |