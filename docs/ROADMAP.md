# Roadmap

The roadmap is intentionally vertical. Real workflows should teach the abstraction before the public adapter API expands.

## 0.1 — Project shell (current)

- Runnable fictional demo
- Adapter protocol
- Catalog, media, account, and operations views
- Privacy-safe view models
- Read-only posture
- Tests and CI

## 0.2 — Catalog governance

First implemented slice: a read-only, in-memory CSV staging core with an explicit field declaration, exact-header validation, and deterministic `create` / `update` / `unchanged` previews. It has no upload route, apply command, real-data adapter, or audit sink yet.

- Catalog schema declaration
- Staged CSV/XLSX import
- Validation and conflict reporting
- Before/after diff
- Transactional apply interface
- Append-only audit events
- Canonical export hook

## 0.3 — Media review

- Quarantine reasons and lifecycle
- Metadata validation
- Deliberate, audited reveal capability
- Approve/reject/archive adapter commands
- Orphan and storage checks

## 0.4 — User support

- Exact account lookup as a separate capability
- Session revocation command
- Product-defined recovery workflow
- Export/deletion request lifecycle
- Retention and read-back verification

## 0.5 — Operational assurance

- Backup-age and restore evidence
- Schema and release version checks
- Storage thresholds
- Adapter health reporting
- Deployment guide and threat model

## Deliberately deferred

- Multi-tenant hosting
- Plugin marketplace
- Generic SQL console
- Automated content moderation
- Public-internet deployment defaults
