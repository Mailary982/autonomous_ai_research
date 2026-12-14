from fastapi.testclient import TestClient


def test_e2e_company_due_diligence_with_calculator(client: TestClient) -> None:
    resp = client.post(
        "/api/v1/research/runs",
        json={
            "objective": "Analyze Acme Cloud Corp FY2026 financials, competitors and risks",
            "output_format": "markdown",
            "workflow_mode": "multi_agent",
            "execute_immediately": True,
        },
    )
    assert resp.status_code == 201
    run_id = resp.json()["id"]

    report = client.get(f"/api/v1/research/runs/{run_id}/report").json()
    md = report["content_markdown"]
    assert "1,240" in md
    assert "26.5" in md or "26.53" in md
    assert "Nebula Data Systems" in md or "concentration" in md


def test_e2e_conflicting_sources_surfaced_with_uncertainty(client: TestClient) -> None:
    resp = client.post(
        "/api/v1/research/runs",
        json={
            "objective": "Assess enterprise AI platform adoption rates and spending growth in 2026",
            "workflow_mode": "multi_agent",
            "execute_immediately": True,
        },
    )
    assert resp.status_code == 201
    run_id = resp.json()["id"]

    conflicts = client.get(f"/api/v1/research/runs/{run_id}/conflicts").json()
    assert len(conflicts) >= 1
    assert conflicts[0]["resolution_status"] == "SURFACED"

    claims = client.get(f"/api/v1/research/runs/{run_id}/claims").json()["items"]
    assert any(c["status"] == "CONFLICTED" for c in claims)
