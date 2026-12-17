from app_steward import create_app


def test_media_queue_shows_metadata_without_rendering_private_media():
    app = create_app({"TESTING": True})

    response = app.test_client().get("/media")
    html = response.get_data(as_text=True)

    assert response.status_code == 200
    assert "media_demo_01" in html
    assert "validation quarantine" in html
    assert "Only deliberate review actions may reveal media" in html
    assert "<img" not in html
