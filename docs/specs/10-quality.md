# Spec 10: quality
## Tests
- Tests are written from scratch. pytest. Unit and integration tests. Coverage target 82%.
- Test first: money rules, reconciliation, permissions.
## Docs
- Docs are markdown files in docs/ plus a project README.md in the repo root. Also OpenAPI, ADRs (architecture decision records), coding rules and style guide.
- No deploy docs or deploy settings (the domain was taken down).
## KISS
- Simplest solution. Less code is better. No over-engineering, no new library unless needed, no features for the future.
## Security and privacy (Kenya Data Protection Act 2019)
- Collect only the personal data the specs list. Show each user only what their role needs.
- HTTPS everywhere. Never write personal data to logs. Passwords hashed (argon2 or bcrypt).
- Owner decision: no registration with the Office of the Data Protection Commissioner.
## Files
- Uploads (bank statements, receipts) go to private S3-compatible object storage. The database keeps only the file path.
- Files are never public. They are served through the API with a role check.
- Allowed: .xlsx for statements; PDF, JPG, PNG for receipts. Max 10 MB per file.
