from typing import Protocol

from app_steward.models import (
    AccountSummary,
    CatalogRecord,
    DashboardCounts,
    MediaSummary,
)


class StewardAdapter(Protocol):
    """Narrow integration surface; implementations expose summaries, not raw databases."""

    def dashboard_counts(self) -> DashboardCounts: ...

    def account_summaries(self) -> tuple[AccountSummary, ...]: ...

    def catalog_records(self) -> tuple[CatalogRecord, ...]: ...

    def media_queue(self) -> tuple[MediaSummary, ...]: ...
