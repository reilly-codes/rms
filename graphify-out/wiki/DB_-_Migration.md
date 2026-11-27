# Database & Migration (db)

- label: `alembic/env.py`
- label: `alembic/script.py.mako`
- label: `alembic.ini`

entries:
- `alembic/` is the focal point of migrations; main entry `env.py` drives environ via SQLAlchemy url from `.env` (ignored). Applies `script.py.mako` template for new migration files; runtime uses current HEAD revision.
- `alembic.ini` centralizes config but overrides via SQLALCHEMY_URL in `env.py` to stay 12-factor

related: none (leaf in current corpus, no inbound import further than self)