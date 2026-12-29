# AuthenticateResponse

Either the next step in a multi-factor flow (`status`, `nextStep`, `allowedMethods`, `authProviders`)
or final tokens (`message`, `accessToken`, and `refreshToken` or `session: cookie`).



## Supported Types

### `models.AuthenticateMultiStepResponse`

```python
value: models.AuthenticateMultiStepResponse = /* values here */
```

### `models.AuthenticateFinalResponse`

```python
value: models.AuthenticateFinalResponse = /* values here */
```

