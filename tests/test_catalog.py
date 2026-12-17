from app_steward import create_app


def test_catalog_page_marks_demo_records_and_governed_workflow():
    app = create_app({"TESTING": True})

    response = app.test_client().get("/catalog")
    html = response.get_data(as_text=True)

    assert response.status_code == 200
    assert "North Fork No. 7" in html
    assert "Fictional Distilling Co." in html
    assert "Demo data" in html
    assert "Stage → validate → preview diff → apply" in html
