# Graph Report - rms-backend  (2026-11-28)

## Corpus Check
- 166 files · ~40,067 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 2, .ini 2, .mako 1)

## Summary
- 982 nodes · 2346 edges · 110 communities (41 shown, 69 thin omitted)
- Extraction: 90% EXTRACTED · 10% INFERRED · 0% AMBIGUOUS · INFERRED: 238 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `e6318b33`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- payments.py
- User
- tenants.py
- FastAPI
- House
- auth_service.py
- app/models
- maintenance_bills.py
- property_assignments.py
- typing
- Spec 13: data models (final draft)
- codemap.py
- app/routers
- app/schemas
- Prompts (copy, paste, replace the words in CAPS)
- transactions.py
- Spec 05: invoices
- 2dcdc6a23fb7_made_rent_end_optional.py
- RMS agent kit (final)
- routers/broadcast.py
- app/core
- Spec 01: authentication
- RMS agent kit
- sqlalchemy
- RMS spec: overview (start here)
- Spec 04: tenants and tenancies
- Spec 09: notifications, reports, logs
- Spec 10: quality
- tests
- app/services
- Spec 02: roles and permissions
- Spec 03: properties and units
- Spec 06: receipts, ledger, credit
- app
- tests/routers
- graphify.js
- app/utils
- Pending items (nothing here blocks the rest of the work)
- app/scripts
- CODEMAP (generated, do not edit)
- tools
- alembic
- Spec 07: reconciliation
- CODEMAP (generated, do not edit)
- .agent/codemap/routes.md
- 0000-template.md
- rules.md
- 08-maintenance.md
- 11-open-items.md
- 12-codebase-gaps.md
- tasks.md
- --force/.agent/codemap/routes.md
- code-map/SKILL.md
- context-budget/SKILL.md
- gap-report/SKILL.md
- map-codebase/SKILL.md
- money-ledger-rules/SKILL.md
- permission-check/SKILL.md
- run-task/SKILL.md
- update-docs/SKILL.md
- write-rules/SKILL.md
- write-tests/SKILL.md
- check.sh
- notify.sh
- .dockerignore
- .env.example
- lint.yml
- test.yml
- .pre-commit-config.yaml
- Dockerfile
- alembic.ini
- script.py.mako
- existing graph.json
- pyproject.toml
- requirements.txt
- ctx.sh
- routers/property_settings.py
- database.py
- conftest.py
- media.py
- find_and_remap_columns.py
- refresh_token.py

## God Nodes (most connected - your core abstractions)
1. `User` - 121 edges
2. `Property` - 47 edges
3. `House` - 38 edges
4. `TenantUnit` - 31 edges
5. `Tenant` - 28 edges
6. `Spec 13: data models (final draft)` - 28 edges
7. `get_password_hash()` - 25 edges
8. `get_current_active_user()` - 25 edges
9. `Invoice` - 22 edges
10. `InvoiceService` - 18 edges

## Surprising Connections (you probably didn't know these)
- `Test setup for this repo (tested on the repo, 2 smoke tests pass)` --references--> `seed_roles()`  [INFERRED]
  .opencode/skills/write-tests/references/test-patterns.md → app/core/database.py
- `Test setup for this repo (tested on the repo, 2 smoke tests pass)` --references--> `get_current_active_user()`  [INFERRED]
  .opencode/skills/write-tests/references/test-patterns.md → app/services/auth_service.py
- `Hard rules` --references--> `read()`  [INFERRED]
  AGENTS.md → tools/codemap.py
- `Test setup for this repo (tested on the repo, 2 smoke tests pass)` --references--> `session()`  [INFERRED]
  .opencode/skills/write-tests/references/test-patterns.md → tests/conftest.py
- `Test setup for this repo (tested on the repo, 2 smoke tests pass)` --references--> `client()`  [INFERRED]
  .opencode/skills/write-tests/references/test-patterns.md → tests/conftest.py

## Import Cycles
- None detected.

## Communities (110 total, 69 thin omitted)

### Community 0 - "payments.py"
Cohesion: 0.08
Nodes (53): Payment, PaymentBase, PaymentStatus, Enum, SQLModel, str, Transaction, create_payment() (+45 more)

### Community 1 - "User"
Cohesion: 0.06
Nodes (70): active_user, allowed_roles: A list of strings matching system roles (case-insensitive).…, RoleChecker, get_password_hash(), PasswordToken, SQLModel, User, archive_caretaker() (+62 more)

### Community 2 - "tenants.py"
Cohesion: 0.12
Nodes (37): Tenant, TenantUnit, archive_tenant_endpoint(), create_tenant(), edit_tenant_details(), get_all_tenants(), get_current_tenant(), get_single_tenant() (+29 more)

### Community 3 - "FastAPI"
Cohesion: 0.21
Nodes (10): get_all_landlord_units(), Depends, get, SessionDep, stay_alive(), PropertyBase, SQLModel, get_current_active_user() (+2 more)

### Community 4 - "House"
Cohesion: 0.09
Nodes (43): House, create_property_unit(), delete_property_unit(), edit_property_unit(), get_all_units_in_property(), get_single_property_unit(), delete, Depends (+35 more)

### Community 5 - "auth_service.py"
Cohesion: 0.12
Nodes (40): clear_auth_cookies(), create_access_token(), create_refresh_token(), _create_token(), decode_token(), Response, set_access_cookie(), set_auth_cookies() (+32 more)

### Community 6 - "app/models"
Cohesion: 0.14
Nodes (14): app/models, app/models/base.py (1 lines), app/models/house.py (19 lines), app/models/invoice.py (20 lines), app/models/maintenance_bill.py (12 lines), app/models/payment.py (39 lines), app/models/property_assignment.py (34 lines), app/models/property.py (19 lines) (+6 more)

### Community 7 - "maintenance_bills.py"
Cohesion: 0.13
Nodes (30): MaintenanceBill, edit_maintenance_issue_status(), get_all_maintenance_requests(), Depends, get, patch, post, require_management (+22 more)

### Community 8 - "property_assignments.py"
Cohesion: 0.09
Nodes (35): PropertyAssignment, Grants a Caretaker or Property Manager (user_id) access to a specific Property.…, assign_caretaker_or_manager(), assign_property_manager_by_email(), list_my_assignments(), delete, Depends, get (+27 more)

### Community 9 - "typing"
Cohesion: 0.06
Nodes (73): Run migrations in 'offline' mode. This configures the context with just a URL…, Run migrations in 'online' mode. In this scenario we need to create an Engine…, run_migrations_offline(), run_migrations_online(), Invoice, Property, Enum, str (+65 more)

### Community 10 - "Spec 13: data models (final draft)"
Cohesion: 0.07
Nodes (28): Agency NEW, AuditLog NEW, Enums (final), House (unit), Invoice, InvoiceEdit NEW, InvoiceLine (extends the existing UtilityBill table), LedgerEntry NEW (one ledger per tenancy, two accounts, append only) (+20 more)

### Community 11 - "codemap.py"
Cohesion: 0.09
Nodes (30): Files, graphify, Hard rules, Karpathy Coding Guidelines, Reply format (5 lines), Reply format (5 lines), RMS backend: agent rules (loaded every turn, so keep it short), Tool limits (+22 more)

### Community 12 - "app/routers"
Cohesion: 0.13
Nodes (15): app/routers, app/routers/auth.py (66 lines), app/routers/broadcast.py (75 lines), app/routers/houses.py (106 lines), app/routers/__init__.py (26 lines), app/routers/invoices.py (153 lines), app/routers/maintenance_bills.py (73 lines), app/routers/payments.py (200 lines) (+7 more)

### Community 13 - "app/schemas"
Cohesion: 0.13
Nodes (14): app/schemas, app/schemas/broadcast.py (13 lines), app/schemas/house.py (22 lines), app/schemas/invoice.py (31 lines), app/schemas/maintenance_bill.py (37 lines), app/schemas/payment.py (49 lines), app/schemas/property_assignment.py (26 lines), app/schemas/property.py (5 lines) (+6 more)

### Community 14 - "Prompts (copy, paste, replace the words in CAPS)"
Cohesion: 0.15
Nodes (12): A decision changed (S), A pending item is ready (S or B), Docs (S), Every session, First setup (B), Money change (B), Permission audit (B), Prompts (copy, paste, replace the words in CAPS) (+4 more)

### Community 15 - "transactions.py"
Cohesion: 0.23
Nodes (11): get_all_transactions(), datetime, Depends, get, post, require_landlord, SessionDep, UploadFile (+3 more)

### Community 16 - "Spec 05: invoices"
Cohesion: 0.18
Nodes (10): Billing, Edits, Invoice lines, Invoice number, Invoice types, Maintenance charged to tenant, Spec 05: invoices, States (+2 more)

### Community 18 - "RMS agent kit (final)"
Cohesion: 0.20
Nodes (9): Contents, Download these instead of writing them, How the prompts save tokens and prevent empty output, Install (5 minutes), Notes, RMS agent kit (final), The 10 skills, The flow (+1 more)

### Community 19 - "routers/broadcast.py"
Cohesion: 0.25
Nodes (9): post, SessionDep, send_broadcast_to_user(), BroadcastBase, MessageType, Enum, SQLModel, str (+1 more)

### Community 20 - "app/core"
Cohesion: 0.25
Nodes (7): app/core, app/core/config.py (34 lines), app/core/database.py (81 lines), app/core/__init__.py (5 lines), app/core/media.py (60 lines), app/core/roles.py (52 lines), app/core/security.py (80 lines)

### Community 21 - "Spec 01: authentication"
Cohesion: 0.25
Nodes (7): Archive, Forgot password, Login, Passwords, Set-password link, Spec 01: authentication, Tokens (JWT)

### Community 22 - "RMS agent kit"
Cohesion: 0.25
Nodes (7): Download these instead of writing them, Install (5 minutes), Model setup, Notes, RMS agent kit, The 9 skills (written for this project), What is inside

### Community 25 - "RMS spec: overview (start here)"
Cohesion: 0.29
Nodes (6): Files, Glossary, How to use these specs, Out of scope for now, RMS spec: overview (start here), Stack and basics

### Community 26 - "Spec 04: tenants and tenancies"
Cohesion: 0.29
Nodes (6): Deposit, Move-out (no workflow), Returning tenant, Spec 04: tenants and tenancies, Tenancy, Tenant

### Community 27 - "Spec 09: notifications, reports, logs"
Cohesion: 0.29
Nodes (6): Audit log and system log, Events that send an email, Notices (staff to tenants), Notifications, Reports, Spec 09: notifications, reports, logs

### Community 28 - "Spec 10: quality"
Cohesion: 0.29
Nodes (6): Docs, Files, KISS, Security and privacy (Kenya Data Protection Act 2019), Spec 10: quality, Tests

### Community 29 - "tests"
Cohesion: 0.33
Nodes (5): tests, tests/conftest.py (44 lines), tests/test_auth.py (107 lines), tests/test_base.py (76 lines), tests/test_smoke.py (8 lines)

### Community 30 - "app/services"
Cohesion: 0.15
Nodes (12): app/services, app/services/access_control.py (65 lines), app/services/archive_service.py (50 lines), app/services/auth_service.py (112 lines), app/services/cascade_delete.py (106 lines), app/services/house_service.py (77 lines), app/services/invoice_service.py (219 lines), app/services/maintenance_service.py (119 lines) (+4 more)

### Community 31 - "Spec 02: roles and permissions"
Cohesion: 0.33
Nodes (5): Agency, Assignment, Matrix (L=landlord, PM, CT=caretaker, TN=tenant, AA=agency admin). Y=yes, N=no, Roles, Spec 02: roles and permissions

### Community 32 - "Spec 03: properties and units"
Cohesion: 0.33
Nodes (5): Archive, Fields, Property settings (configurable by the landlord, per property), Reading tenants, Spec 03: properties and units

### Community 33 - "Spec 06: receipts, ledger, credit"
Cohesion: 0.33
Nodes (5): Credit, Deposit, Ledger, Receipts, Spec 06: receipts, ledger, credit

### Community 34 - "app"
Cohesion: 0.40
Nodes (4): app, app/api.py (64 lines), app/__init__.py (1 lines), app/main.py (50 lines)

### Community 35 - "tests/routers"
Cohesion: 0.40
Nodes (4): tests/routers, tests/routers/test_auth.py (45 lines), tests/routers/test_properties.py (28 lines), tests/routers/test_tenants.py (49 lines)

### Community 36 - "graphify.js"
Cohesion: 0.40
Nodes (3): IMPORTANT: keep the reminder string free of backticks and $(...) constructs., ref_fs, ref_path

### Community 37 - "app/utils"
Cohesion: 0.50
Nodes (3): app/utils, app/utils/find_and_remap_columns.py (40 lines), app/utils/__init__.py (1 lines)

### Community 38 - "Pending items (nothing here blocks the rest of the work)"
Cohesion: 0.50
Nodes (3): Assumptions made while finalizing (change them if wrong), Needs the owner, Pending items (nothing here blocks the rest of the work)

### Community 104 - "routers/property_settings.py"
Cohesion: 0.22
Nodes (17): PropertySettings, SQLModel, Settings per property, landlord-controlled., get_property(), Depends, get, patch, require_landlord (+9 more)

### Community 105 - "database.py"
Cohesion: 0.23
Nodes (11): Settings, create_db_and_tables(), get_session(), lifespan(), seed_roles(), SQLModel, Role, dotenv (+3 more)

### Community 106 - "conftest.py"
Cohesion: 0.19
Nodes (10): fastapi_testclient, importlib, Test setup for this repo (tested on the repo, 2 smoke tests pass), pkgutil, sqlalchemy_pool, client(), db_engine(), fixture (+2 more)

### Community 107 - "media.py"
Cohesion: 0.40
Nodes (4): _ensure_dir(), UploadFile, Saves an uploaded file under MEDIA_ROOT/subdir/<uuid><ext> and returns the path…, save_upload_file()

### Community 108 - "find_and_remap_columns.py"
Cohesion: 0.67
Nodes (3): find_and_remap(), normalize(), DataFrame

## Knowledge Gaps
- **203 isolated node(s):** `Settings`, `check.sh script`, `ctx.sh script`, `notify.sh script`, `Parts` (+198 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 468 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **69 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `User` connect `User` to `payments.py`, `tenants.py`, `FastAPI`, `House`, `auth_service.py`, `maintenance_bills.py`, `property_assignments.py`, `typing`, `routers/property_settings.py`, `transactions.py`?**
  _High betweenness centrality (0.163) - this node is a cross-community bridge._
- **Why does `app/routers` connect `app/routers` to `FastAPI`?**
  _High betweenness centrality (0.021) - this node is a cross-community bridge._
- **Why does `app/models` connect `app/models` to `conftest.py`?**
  _High betweenness centrality (0.019) - this node is a cross-community bridge._
- **Are the 66 inferred relationships involving `User` (e.g. with `get_all_landlord_units()` and `RoleChecker`) actually correct?**
  _`User` has 66 INFERRED edges - model-reasoned connections that need verification._
- **Are the 21 inferred relationships involving `Property` (e.g. with `get_all_landlord_units()` and `create_property_unit()`) actually correct?**
  _`Property` has 21 INFERRED edges - model-reasoned connections that need verification._
- **Are the 15 inferred relationships involving `House` (e.g. with `get_all_landlord_units()` and `get_single_property_unit()`) actually correct?**
  _`House` has 15 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Settings`, `check.sh script`, `ctx.sh script` to the rest of the system?**
  _203 weakly-connected nodes found - possible documentation gaps or missing edges._