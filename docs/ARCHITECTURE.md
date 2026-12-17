# Architecture

## Boundary

App Steward is a separate operator application. It should not be mounted as an ordinary public route inside the consumer product.

```text
Operator browser
      │
      ▼
App Steward ── narrow adapter ── application services / governed data views
      │
      └── audit sink
```

For a production deployment, reach the workbench through a private access layer such as an SSH tunnel, VPN, or identity-aware proxy. Network privacy does not replace application authentication and authorization.

## Adapter rule

Adapters translate a product-specific model into purpose-built view models:

- `DashboardCounts`
- `CatalogRecord`
- `MediaSummary`
- `AccountSummary`

The public protocol intentionally does not expose raw SQL execution, filesystem browsing, credential retrieval, or unrestricted object loading.

## Read path

1. A route requests a bounded summary from the adapter.
2. The adapter applies product-specific authorization and privacy policy.
3. The route renders only the returned fields.
4. Templates do not infer or bypass policy.

## Future write path

No write path is implemented in the shell. A governed command should eventually require:

1. operator authentication and capability check;
2. CSRF or equivalent request integrity;
3. validation against a product-specific schema;
4. immutable before/after diff;
5. explicit confirmation and operator reason;
6. one transaction or compensating rollback;
7. append-only audit event;
8. read-back verification.

## Privacy posture

Account screens use opaque IDs and operational summaries. Media queues show metadata before content. An implementation may add deliberate reveal actions, but those actions must be individually authorized, narrowly scoped, and audited.

## Demo adapter

`DemoAdapter` contains only fictional records. It exists to make the repository runnable and to provide a contract test target. It is not a production storage backend.
