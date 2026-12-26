# Architecture

## Product boundary

App Steward is an open-source operator application that presents a customizable management workspace for a connected software project. The reusable core owns navigation, presentation, capability governance, audit conventions, and integration diagnostics. The connected project remains the authority for its data, permissions, analytics, and business rules.

The current implementation is a Flask reference application. The integration contract should not assume that every connected product is itself Flask-based.

```text
Authorized operator
        │
        ▼
App Steward UI ── workspace definition ── project-specific navigation/views
        │
        └──── versioned adapter ───────── application services / governed data views
                                            │
                                            ├── analytics provider
                                            └── audit + command execution
```

App Steward should normally run separately from a public consumer application, even when its UI is visually integrated into that product's operator experience. Production access requires an authenticated private or identity-aware boundary. Network privacy does not replace application authentication and authorization.

## Workspace definition

A connected project defines its Steward workspace rather than inheriting four mandatory product areas. A versioned workspace definition should eventually describe:

- project name, environment, and connection state;
- navigation groups and management areas;
- record views, fields, labels, filters, and safe display rules;
- dashboard metrics, analytics, and time ranges;
- available commands and required operator capabilities;
- preview, confirmation, reason, audit, and rollback requirements;
- empty, unavailable, stale, and connection-error states.

The present Catalog, Media, Accounts, and Operations routes are a fixed fictional starter workspace. They are implementation scaffolding and reusable examples, not the final extension model.

## Adapter rule

Adapters translate a project's own model and services into versioned Steward capabilities. They may expose purpose-built records, aggregates, analytics, and governed commands. They must not hand the workbench unrestricted SQL execution, arbitrary filesystem browsing, credential retrieval, source-code mutation, or unrestricted object loading.

A project is “connected” only when Steward can identify the adapter version, verify compatibility, check health, and report unavailable capabilities clearly. Steward must fail closed when the contract is missing, incompatible, or ambiguous.

The initial adapter currently exposes these starter view models:

- `DashboardCounts`
- `CatalogRecord`
- `MediaSummary`
- `AccountSummary`

These types are a first vertical slice, not a complete or permanent universal schema.

## Read and analytics path

1. A route requests a declared record view or analytic from the adapter.
2. The adapter applies project-specific authorization, privacy policy, filtering, and aggregation.
3. Steward renders only declared fields and labels.
4. Templates do not infer fields or bypass project policy.
5. The interface identifies freshness, scope, and unavailable data where those facts matter.

Analytics should be project-defined aggregates or bounded datasets. Steward is not entitled to ingest every underlying record simply because a chart is requested.

## Governed write path

A declared command should require controls appropriate to its risk:

1. operator authentication and capability check;
2. request-integrity protection such as CSRF defense;
3. validation against a versioned project-specific schema;
4. a preview or immutable before/after diff when meaningful;
5. explicit confirmation and an operator reason for consequential changes;
6. one transaction or a defined compensating rollback;
7. an append-only, privacy-conscious activity event;
8. read-back verification from the connected project;
9. a clear success, partial-failure, or recovery result in the UI.

Routine operators should use these workflows without editing raw source code, issuing SQL, or asking an AI agent to perform the change.

## Customization boundary

Customization must be explicit and reviewable. Safe extension points include workspace manifests, typed view models, adapter methods, templates/components, project branding tokens, permissions, and command schemas. Arbitrary executable configuration downloaded from a connected project is not an acceptable shortcut.

The core should make common integrations easy while allowing a project to supply custom modules where the generic schema is insufficient. Compatibility and migration rules must be versioned.

## DramCircle relationship

DramCircle is the first real design client and should validate whether the public contracts are useful. Its operator experience may embed or link to a DramCircle-styled Steward workspace, but product-specific policy and private data remain in DramCircle's private integration. Reusable seams discovered there are extracted into App Steward without copying private records, credentials, uploads, or production configuration.

## Demo adapter

`DemoAdapter` contains only fictional records. It keeps the public repository runnable and provides a contract-test target. It is not a production storage backend and must not quietly become the extension architecture by example alone.
