# App Steward

An open-source, customizable control panel for operating software projects without making routine administration depend on raw code, direct database access, or an AI agent.

App Steward gives developers and project owners an easy-to-navigate interface for approved edits, audits, analytics, activity history, and maintenance workflows. Each connected project chooses what Steward can display and do through an explicit integration contract.

> **Status:** early reference implementation. The current Flask demo uses fictional data and a fixed starter workspace. It proves initial interaction and safety patterns; it is not yet the configurable product described below, and no destructive actions are implemented.

## Product promise

Connect a supported project, describe its management capabilities, and receive a purpose-built Steward workspace that helps an authorized operator:

- update project data, settings, and governed resources through forms and previews;
- audit important records, configuration, storage, and operational state;
- review project-defined analytics and trends;
- follow a clear history of operator and system activity;
- run routine maintenance without editing source code or using an AI agent;
- customize navigation, labels, views, fields, dashboards, and allowed actions for that project.

DramCircle is the first real design client. Its Steward workspace will eventually appear as a cohesive part of the DramCircle operator interface. The reusable connection, customization, audit, analytics, and governance foundations belong in this public repository; DramCircle credentials, private policy, user data, uploads, catalog contents, and production configuration do not.

## How projects connect

A project integrates through a versioned adapter and workspace definition. Together they specify:

- project identity and connection health;
- navigation and available management areas;
- purpose-built records, fields, filters, and analytics;
- governed commands and their validation requirements;
- permissions, sensitive-data handling, audit events, and rollback behavior.

This is not zero-configuration access to every repository or deployment. A project must provide or install a compatible integration. App Steward must never guess how to mutate an unfamiliar project or receive unrestricted database, filesystem, credential, or source access merely for convenience.

The current Catalog, Media, Accounts, and Operations screens are a fictional starter workspace inspired by common needs. They are examples, not mandatory modules or the permanent shape of every Steward installation.

## Design goals

1. **Easy to connect:** documented integration contract, health checks, useful errors, and starter examples.
2. **Easy to navigate:** project-defined navigation, clear language, responsive screens, search/filter support, and obvious safe defaults.
3. **Customizable:** developers control management areas, labels, fields, analytics, permissions, and commands without forking the core for every project.
4. **Useful without raw code:** recurring operations happen through focused UI workflows rather than source edits, SQL consoles, or agent prompts.
5. **Auditable:** consequential actions produce useful, privacy-conscious activity records and read-back evidence.
6. **Safe by construction:** least privilege, previews, explicit confirmation, authorization, and rollback planning scale with the risk of an action.
7. **Open source and portable:** the public core remains reusable, documented, testable, and free of any design client's private data.

## Current reference areas

The fictional demo currently shows four starter areas:

- **Catalog:** governed reference-data curation and staged batch changes
- **Media:** metadata-first quarantine and review queues
- **Accounts:** privacy-conscious support summaries
- **Operations:** read-only health and maintenance posture

Future integrations may use all, some, or none of these names and may define different project-specific areas.

## Principles

1. Private or sensitive content is never a default view.
2. Read-only is the default until a capability explicitly declares a governed write path.
3. Adapters expose narrow records, analytics, and commands—not arbitrary database access.
4. Sensitive actions require authorization, validation, preview, confirmation, an audit event, and rollback or recovery planning.
5. Demo data is synthetic and visibly labeled.
6. Imports are staged and validated before any transaction applies them.
7. The interface must explain connection failures and unavailable capabilities without requiring the operator to inspect code.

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
│   ├── base.py       # current narrow integration protocol
│   └── demo.py       # synthetic public demonstration
├── templates/        # current starter-workspace screens
├── static/           # responsive interface
├── __init__.py       # Flask reference application factory
└── models.py         # current privacy-safe view models
docs/
├── ARCHITECTURE.md
├── PRODUCT_DIRECTION.md
└── ROADMAP.md
tests/
```

## Non-goals

- General-purpose SQL or filesystem administration
- Automatic unrestricted access to arbitrary repositories or deployments
- A browser that exposes all private user content
- AI-only administration or a requirement to use an AI agent
- Automatic moderation decisions
- Publicly exposed, unauthenticated administration routes
- A replacement for backups, observability, or application-level authorization

## Security

Do not expose this development shell to the public internet. Authentication, CSRF protection for writes, deployment hardening, capability authorization, secrets handling, and integration-specific threat review are required before real operational use. See [SECURITY.md](SECURITY.md).

## License

MIT — see [LICENSE](LICENSE).
