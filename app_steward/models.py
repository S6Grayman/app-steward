from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class DashboardCounts:
    catalog_records: int
    account_summaries: int
    media_needing_review: int


@dataclass(frozen=True, slots=True)
class AccountSummary:
    opaque_id: str
    display_name: str
    state: str
    pour_count: int
    storage_bytes: int


@dataclass(frozen=True, slots=True)
class CatalogRecord:
    opaque_id: str
    name: str
    maker: str
    category: str
    verification: str


@dataclass(frozen=True, slots=True)
class MediaSummary:
    opaque_id: str
    reason: str
    audience: str
    byte_size: int
    validation_state: str
