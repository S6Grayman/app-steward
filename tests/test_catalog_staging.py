import pytest

import app_steward


def test_stage_catalog_csv_previews_create_update_and_unchanged_rows():
    assert hasattr(app_steward, "stage_catalog_csv"), "catalog staging API is missing"

    preview = app_steward.stage_catalog_csv(
        "id,name,maker\ncat_1,North Fork No. 7,Fictional Distilling Co.\n"
        "cat_2,Lantern Rye,Sample House\n"
        "cat_3,New Bottle,New House\n",
        fields=("id", "name", "maker"),
        identity_field="id",
        existing_rows=(
            {
                "id": "cat_1",
                "name": "North Fork No. 7",
                "maker": "Old Fictional Distilling Co.",
            },
            {"id": "cat_2", "name": "Lantern Rye", "maker": "Sample House"},
        ),
    )

    assert [(row.identity, row.action) for row in preview.rows] == [
        ("cat_1", "update"),
        ("cat_2", "unchanged"),
        ("cat_3", "create"),
    ]
    assert preview.rows[0].before["maker"] == "Old Fictional Distilling Co."
    assert preview.rows[0].after["maker"] == "Fictional Distilling Co."
    assert preview.has_changes is True


def test_stage_catalog_csv_rejects_missing_or_unexpected_columns():
    with pytest.raises(ValueError, match="CSV headers must exactly match"):
        app_steward.stage_catalog_csv(
            "id,name,private_notes\ncat_1,North Fork,do not import\n",
            fields=("id", "name", "maker"),
            identity_field="id",
            existing_rows=(),
        )


def test_stage_catalog_csv_rejects_duplicate_identities_in_csv():
    with pytest.raises(ValueError, match=r"Duplicate identity in staged CSV: cat_1$") as caught:
        app_steward.stage_catalog_csv(
            "id,name,maker\ncat_1,North Fork,Sample House\ncat_1,Lantern Rye,Other House\n",
            fields=("id", "name", "maker"),
            identity_field="id",
            existing_rows=(),
        )
    message = str(caught.value)
    assert "North Fork" not in message
    assert "Lantern Rye" not in message


def test_stage_catalog_csv_rejects_duplicate_blank_identities_in_csv():
    with pytest.raises(ValueError, match=r"Blank identity in staged CSV$") as caught:
        app_steward.stage_catalog_csv(
            "id,name,maker\n,Blank One,Sample House\n,Blank Two,Other House\n",
            fields=("id", "name", "maker"),
            identity_field="id",
            existing_rows=(),
        )
    message = str(caught.value)
    assert "Blank One" not in message
    assert "Blank Two" not in message


def test_stage_catalog_csv_rejects_duplicate_identities_in_existing_rows():
    with pytest.raises(ValueError, match=r"Duplicate identity in existing rows: cat_1$") as caught:
        app_steward.stage_catalog_csv(
            "id,name,maker\ncat_1,North Fork,Sample House\n",
            fields=("id", "name", "maker"),
            identity_field="id",
            existing_rows=(
                {"id": "cat_1", "name": "First Record", "maker": "Sample House"},
                {"id": "cat_1", "name": "Second Record", "maker": "Other House"},
            ),
        )
    message = str(caught.value)
    assert "First Record" not in message
    assert "Second Record" not in message


def test_stage_catalog_csv_rejects_empty_identity_in_csv():
    with pytest.raises(ValueError, match=r"Blank identity in staged CSV$") as caught:
        app_steward.stage_catalog_csv(
            "id,name,maker\n,North Fork,Sample House\n",
            fields=("id", "name", "maker"),
            identity_field="id",
            existing_rows=(),
        )
    assert "North Fork" not in str(caught.value)


def test_stage_catalog_csv_rejects_whitespace_only_identity_in_csv():
    with pytest.raises(ValueError, match=r"Blank identity in staged CSV$") as caught:
        app_steward.stage_catalog_csv(
            "id,name,maker\n   ,Lantern Rye,Sample House\n",
            fields=("id", "name", "maker"),
            identity_field="id",
            existing_rows=(),
        )
    assert "Lantern Rye" not in str(caught.value)


def test_stage_catalog_csv_rejects_empty_identity_in_existing_rows():
    with pytest.raises(ValueError, match=r"Blank identity in existing rows$") as caught:
        app_steward.stage_catalog_csv(
            "id,name,maker\ncat_1,North Fork,Sample House\n",
            fields=("id", "name", "maker"),
            identity_field="id",
            existing_rows=({"id": "", "name": "Orphan Record", "maker": "Sample House"},),
        )
    assert "Orphan Record" not in str(caught.value)


def test_stage_catalog_csv_rejects_whitespace_only_identity_in_existing_rows():
    with pytest.raises(ValueError, match=r"Blank identity in existing rows$") as caught:
        app_steward.stage_catalog_csv(
            "id,name,maker\ncat_1,North Fork,Sample House\n",
            fields=("id", "name", "maker"),
            identity_field="id",
            existing_rows=({"id": "   ", "name": "Padded Record", "maker": "Sample House"},),
        )
    assert "Padded Record" not in str(caught.value)


def test_stage_catalog_csv_treats_matching_declared_fields_as_unchanged_despite_extra_existing_keys():
    preview = app_steward.stage_catalog_csv(
        "id,name,maker\ncat_1,North Fork,Sample House\n",
        fields=("id", "name", "maker"),
        identity_field="id",
        existing_rows=(
            {
                "id": "cat_1",
                "name": "North Fork",
                "maker": "Sample House",
                "private_notes": "do not preview",
            },
        ),
    )

    assert preview.rows[0].action == "unchanged"
    assert preview.has_changes is False


def test_stage_catalog_csv_before_mapping_contains_only_declared_fields():
    preview = app_steward.stage_catalog_csv(
        "id,name,maker\ncat_1,North Fork,Sample House\n",
        fields=("id", "name", "maker"),
        identity_field="id",
        existing_rows=(
            {
                "id": "cat_1",
                "name": "North Fork",
                "maker": "Sample House",
                "private_notes": "do not preview",
            },
        ),
    )

    before = preview.rows[0].before
    assert before is not None
    assert tuple(before) == ("id", "name", "maker")
    assert "private_notes" not in before
    assert "do not preview" not in repr(before)
    assert "do not preview" not in str(dict(before))


def test_stage_catalog_csv_update_before_mapping_contains_only_declared_fields():
    preview = app_steward.stage_catalog_csv(
        "id,name,maker\ncat_1,North Fork,New House\n",
        fields=("id", "name", "maker"),
        identity_field="id",
        existing_rows=(
            {
                "id": "cat_1",
                "name": "North Fork",
                "maker": "Sample House",
                "private_notes": "do not preview",
            },
        ),
    )

    row = preview.rows[0]
    assert row.action == "update"
    assert row.before is not None
    assert tuple(row.before) == ("id", "name", "maker")
    assert row.before["maker"] == "Sample House"
    assert row.after["maker"] == "New House"
    assert "private_notes" not in row.before
    assert "do not preview" not in repr(row.before)
    assert preview.has_changes is True
