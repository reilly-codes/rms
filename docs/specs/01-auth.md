# Spec 01: authentication
## Login
- Email + password. Phone login comes later (phone is still stored).
- No self-registration. A user is created by another user (see 02).
- Email unique across all accounts (lowercase, trimmed). Phone stored as +254..., unique.
- Creating a user with an existing email/phone fails with a clear message. If that account is archived, offer to restore it. Archived email/phone stay reserved.
- Exception, tenants only: when staff add a tenant whose email or phone already belongs to a tenant login, do not create a second login. Link a new tenant record (for that landlord) to the existing login. If the email and the phone belong to two different logins, fail with a clear message.
- Every login account needs its own email. A tenant without email is a record without login; staff enter receipts and requests for them.
## Set-password link
- New user gets a link to set their own password. Sent by email now; SMS later.
- Link works once, expires after 24 hours. Creator can re-send.
## Forgot password
- Reset link by email, works once, expires after 1 hour.
- Reply never says whether the email exists.
## Tokens (JWT)
- Access token 15 minutes. Refresh token 7 days, rotated; revoked on logout, password change, archive.
- Role and landlord are checked on every endpoint.
## Passwords
- Minimum 8 characters. Lock 15 minutes after 5 failed tries. Rate-limit login.
- Store only argon2 or bcrypt hashes. No 2FA.
## Archive
- Archive instead of delete. Archived user cannot log in. Record stays for the landlord.
- Only the landlord can restore an account.
