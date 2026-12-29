# ResyncConnectorConflict

Conflict. Possible reasons:

- A sync is already running, or the connector is locked
- `DESKTOP_OFFLINE` - Local FS: the owner device's desktop app is not connected
- `DESKTOP_UNCLAIMED` - Local FS: no device owns the connector yet

Local FS refusals carry `details.code` and use the
LocalFsDesktopRefusal body; the others use the standard error body.



## Supported Types

### `errors.LocalFsDesktopRefusalError`

```python
value: errors.LocalFsDesktopRefusalError = /* values here */
```

### `errors.ErrorResponse`

```python
value: errors.ErrorResponse = /* values here */
```

