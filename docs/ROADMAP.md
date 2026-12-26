# Roadmap

The roadmap builds one usable vertical workflow at a time while keeping the public core reusable. DramCircle is the first design client, not the only product App Steward may support.

## 0.1 — Reference shell (current)

- Runnable fictional Flask demo
- Fixed starter workspace with Catalog, Media, Accounts, and Operations
- Initial adapter protocol and privacy-safe view models
- Read-only posture
- Tests and CI
- In-progress read-only catalog CSV staging core

The fixed areas are examples, not the final customization model.

## 0.2 — Connection and workspace foundation

Prove that a developer can connect and shape one project without rewriting App Steward's core:

- versioned adapter compatibility and connection-health contract;
- project identity and environment display;
- declarative navigation and management-area metadata;
- clear disconnected, incompatible, unauthorized, stale, and unavailable states;
- starter integration documentation and a second synthetic workspace proving the UI is not hard-coded to DramCircle's four example areas;
- safe branding and label customization;
- contract tests for adapters and workspace definitions.

## 0.3 — DramCircle operator workspace

Use a private DramCircle integration to validate the public seams:

- DramCircle-styled operator navigation within its management experience;
- catalog curation using staged create/update/unchanged previews;
- project-defined account-support, media-review, and operational views;
- no DramCircle credentials, user data, uploads, private policy, catalog contents, or production configuration in this public repository;
- extract only reusable contracts and components back into App Steward.

## 0.4 — Governed updates and activity history

Turn declared project commands into safe, understandable UI workflows:

- typed forms and project-defined validation;
- before/after preview and explicit confirmation;
- transactional apply or documented compensating rollback;
- operator reason and append-only activity event;
- read-back verification and clear partial-failure handling;
- searchable, privacy-conscious activity history;
- capability-based authorization and CSRF protection.

## 0.5 — Audits and analytics

Provide useful project insight without becoming a raw-data browser:

- project-defined audit checks with severity, evidence, and remediation links;
- bounded metrics, trends, filters, time ranges, and freshness indicators;
- export hooks for explicitly approved aggregate results;
- storage, backup-age, schema, release, and integration-health checks;
- dashboards that can be composed per project rather than hard-coded globally.

## 0.6 — Reusable open-source integration kit

Make adoption practical for developers outside DramCircle:

- stable adapter and workspace-definition versions;
- scaffolding or starter packages for common integration patterns;
- complete build-your-first-workspace tutorial;
- extension examples using only synthetic data;
- upgrade and compatibility guidance;
- accessibility, responsive-navigation, and usability acceptance checks;
- production deployment and threat-model guidance.

## Existing catalog component

The current catalog-staging core remains useful as one reusable component: read-only, in-memory CSV staging with explicit fields, exact-header validation, and deterministic `create` / `update` / `unchanged` previews. It does not define App Steward's overall architecture and currently has no upload route, apply command, real-data adapter, or audit sink.

Future catalog work may add schema declarations, CSV/XLSX staging, conflict reporting, transactional apply, append-only activity events, and canonical export hooks—but only as one project-selectable capability.

## Deliberately deferred

- Multi-tenant hosted SaaS
- Plugin marketplace or execution of untrusted extensions
- Generic SQL, filesystem, or source-code console
- Automatic access to arbitrary projects without a compatible integration
- Automated content moderation
- AI as a required operating path
- Public-internet deployment defaults
