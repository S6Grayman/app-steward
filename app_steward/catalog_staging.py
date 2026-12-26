import csv
from collections.abc import Mapping
from dataclasses import dataclass
from io import StringIO


@dataclass(frozen=True, slots=True)
class CatalogPreviewRow:
    identity: str
    action: str
    before: Mapping[str, str] | None
    after: Mapping[str, str]


@dataclass(frozen=True, slots=True)
class CatalogPreview:
    rows: tuple[CatalogPreviewRow, ...]

    @property
    def has_changes(self) -> bool:
        return any(row.action != "unchanged" for row in self.rows)


def stage_catalog_csv(
    csv_text: str,
    *,
    fields: tuple[str, ...],
    identity_field: str,
    existing_rows: tuple[Mapping[str, str], ...],
) -> CatalogPreview:
    existing_by_identity: dict[str, dict[str, str]] = {}
    for row in existing_rows:
        identity = row[identity_field]
        if not identity.strip():
            raise ValueError("Blank identity in existing rows")
        if identity in existing_by_identity:
            raise ValueError(f"Duplicate identity in existing rows: {identity}")
        existing_by_identity[identity] = {field: row[field] for field in fields}
    preview_rows = []
    reader = csv.DictReader(StringIO(csv_text))
    if tuple(reader.fieldnames or ()) != fields:
        raise ValueError("CSV headers must exactly match the declared catalog fields")

    seen_identities: set[str] = set()
    for parsed_row in reader:
        after = {field: parsed_row[field] for field in fields}
        identity = after[identity_field]
        if not identity.strip():
            raise ValueError("Blank identity in staged CSV")
        if identity in seen_identities:
            raise ValueError(f"Duplicate identity in staged CSV: {identity}")
        seen_identities.add(identity)
        before = existing_by_identity.get(identity)
        if before is None:
            action = "create"
        elif before == after:
            action = "unchanged"
        else:
            action = "update"
        preview_rows.append(CatalogPreviewRow(identity, action, before, after))

    return CatalogPreview(tuple(preview_rows))
