from app_steward.models import (
    AccountSummary,
    CatalogRecord,
    DashboardCounts,
    MediaSummary,
)


class DemoAdapter:
    """Synthetic adapter used by the public demo. It contains no real user data."""

    def dashboard_counts(self) -> DashboardCounts:
        return DashboardCounts(
            catalog_records=2,
            account_summaries=2,
            media_needing_review=1,
        )

    def account_summaries(self) -> tuple[AccountSummary, ...]:
        return (
            AccountSummary("acct_demo_01", "CopperFox", "active", 12, 418_000),
            AccountSummary("acct_demo_02", "OakNotebook", "support hold", 4, 126_000),
        )

    def catalog_records(self) -> tuple[CatalogRecord, ...]:
        return (
            CatalogRecord(
                "cat_demo_01",
                "North Fork No. 7",
                "Fictional Distilling Co.",
                "Bourbon-style demo",
                "verified demo",
            ),
            CatalogRecord(
                "cat_demo_02",
                "Lantern Rye",
                "Sample House",
                "Rye-style demo",
                "needs source",
            ),
        )

    def media_queue(self) -> tuple[MediaSummary, ...]:
        return (
            MediaSummary(
                "media_demo_01",
                "validation quarantine",
                "owner-only demo",
                242_000,
                "metadata check required",
            ),
        )
