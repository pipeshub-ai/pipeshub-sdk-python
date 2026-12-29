# Resource

RFC 8707 resource indicator (authorization_code and refresh_token grants). This
instance's `/mcp` URL gets an access token whose `aud` is that URL, which `/mcp`
accepts; any other value is `400 invalid_target`. An authorization_code request
without it gets a token with no audience, as before. A refresh without it keeps the
audience of the refresh token; naming another resource is `400 invalid_target`.



## Supported Types

### `str`

```python
value: str = /* values here */
```

### `List[str]`

```python
value: List[str] = /* values here */
```

