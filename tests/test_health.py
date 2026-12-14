from fastapi.testclient import TestClient


def test_liveness(client: TestClient) -> None:
    resp = client.get("/health/live")
    assert resp.status_code == 200
    assert resp.json() == {"status": "ok"}
    assert "X-Request-ID" in resp.headers


def test_readiness(client: TestClient) -> None:
    resp = client.get("/health/ready")
    assert resp.status_code == 200
    assert resp.json()["status"] == "ready"
    assert resp.json()["database"] == "ok"


def test_root_and_ui_and_metrics(client: TestClient) -> None:
    root = client.get("/")
    assert root.status_code == 200
    assert root.json()["status"] == "running"

    ui = client.get("/ui")
    assert ui.status_code == 200
    assert "Autonomous AI Research" in ui.text

    metrics = client.get("/metrics")
    assert metrics.status_code == 200
    assert "research_runs_created" in metrics.text

    metrics_json = client.get("/metrics?format=json")
    assert metrics_json.status_code == 200
    assert "runs_created" in metrics_json.json()
