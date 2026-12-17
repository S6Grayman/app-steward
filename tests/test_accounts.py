from app_steward import create_app


def test_account_page_exposes_summaries_without_contact_or_private_content():
    app = create_app({"TESTING": True})

    response = app.test_client().get("/accounts")
    html = response.get_data(as_text=True)

    assert response.status_code == 200
    assert "acct_demo_01" in html
    assert "CopperFox" in html
    assert "copper@example.com" not in html
    assert "private pour note" not in html
    assert "Exact account lookup is a deliberate support action" in html
