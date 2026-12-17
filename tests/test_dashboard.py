from app_steward import create_app


def test_dashboard_states_the_privacy_boundary_and_shows_demo_counts():
    app = create_app({"TESTING": True})

    response = app.test_client().get("/")
    html = response.get_data(as_text=True)

    assert response.status_code == 200
    assert "Private content is never a default view" in html
    assert "<strong>2</strong> catalog records" in html
    assert "<strong>2</strong> account summaries" in html
    assert "<strong>1</strong> media item needs review" in html
