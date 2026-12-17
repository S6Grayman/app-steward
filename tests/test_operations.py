from app_steward import create_app


def test_operations_page_is_read_only_and_health_endpoint_is_machine_readable():
    app = create_app({"TESTING": True})
    client = app.test_client()

    page = client.get("/operations")
    health = client.get("/healthz")

    assert page.status_code == 200
    assert b"Read-only by default" in page.data
    assert b"No destructive actions are wired into the demo" in page.data
    assert health.status_code == 200
    assert health.get_json() == {"adapter": "demo", "status": "ok"}
