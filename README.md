# App Steward

A privacy-conscious operator workbench for small owner-operated Flask applications.

App Steward is an opinionated project shell for maintaining reference data, reviewing media metadata, assisting users, and checking operational health without turning an operator console into a surveillance interface.

> **Status:** early project shell. The included adapter and every displayed record are fictional. No destructive actions are implemented.

## Why this exists

Traditional admin dashboards make raw database access convenient. App Steward starts from a different question: **what is the least information an operator needs to complete a legitimate maintenance task?**

The initial shell demonstrates four bounded areas:

- **Catalog:** governed reference-data curation and staged batch changes
- **Media:** metadata-first quarantine and review queues
- **Accounts:** opaque, privacy-safe support summaries
- **Operations:** read-only health and maintenance posture

## Principles

1. Private content is never a default view.
2. Read-only is the default operating mode.
3. Adapters expose narrow operations, not arbitrary database access.
4. Sensitive actions require authorization, preview, confirmation, an audit event, and rollback planning.
5. Demo data is synthetic and visibly labeled.
6. Imports are staged and validated before any transaction applies them.

## Run the demo

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e '.[dev]'
flask --app app_steward run
```

Open <http://127.0.0.1:5000>.

## Verify it

```bash
pytest -q
ruff check .
```

## Project layout

```text
app_steward/
├── adapters/
│   ├── base.py       # narrow integration protocol
│   └── demo.py       # synthetic public demonstration
├── templates/        # operator-workbench screens
├── static/           # restrained, responsive interface
├── __init__.py       # Flask application factory
└── models.py         # privacy-safe view models
docs/
├── ARCHITECTURE.md
└── ROADMAP.md
tests/
```

## Integration direction

A real application supplies an adapter implementing `StewardAdapter`. The adapter should return purpose-built summaries and governed commands. It should not hand the workbench an unrestricted database connection.

The first real design client will remain private while reusable seams are extracted into this repository. Product-specific privacy policy, production configuration, user data, media, and catalog content do not belong here.

## Non-goals

- General-purpose SQL administration
- A browser for private user content
- Automatic moderation decisions
- Publicly exposed `/admin` routes
- A replacement for backups, observability, or application-level authorization

## Security

Do not expose this development shell to the public internet. Authentication, CSRF protection for future writes, deployment hardening, and adapter-specific authorization are required before real operational use. See [SECURITY.md](SECURITY.md).

## License

MIT — see [LICENSE](LICENSE).
