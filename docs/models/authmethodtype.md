# AuthMethodType

Type of authentication method:
- `password`: Email/password authentication
- `otp`: One-time password via email (6-digit, expires in 10 minutes)
- `google`: Google OAuth 2.0
- `microsoft`: Microsoft OAuth 2.0
- `samlSso`: SAML single sign-on. It is held back while the install's license does not
  cover SSO, and once the install has had more users than its license covers for over
  14 days, until it is back within them. It signs in through `/saml/signIn`, never `/userAccount/authenticate`, and must
  be a one-step sign-in
- `github`: no sign-in flow implements it, so `/orgAuthConfig/updateAuthMethod` refuses
  it. A policy saved before that may still name it: `/userAccount/initAuth` never lists
  it and `/userAccount/authenticate` answers `400`

`oauth` (removed in 1.0) and `azureAd` (now `microsoft`) are refused when a policy is
saved. A stored policy that still names one is read without it (`azureAd` reads as
`microsoft`), with `password` added to the first step. A stored `samlSso` is kept
while SAML is held back and read without it until it no longer is; a step it leaves with no other method offers `password` in its place.


## Example Usage

```python
from pipeshub_sdk.models import AuthMethodType

# Open enum: unrecognized values are captured as UnrecognizedStr
value: AuthMethodType = "otp"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"otp"`
- `"password"`
- `"google"`
- `"microsoft"`
- `"samlSso"`
- `"github"`
