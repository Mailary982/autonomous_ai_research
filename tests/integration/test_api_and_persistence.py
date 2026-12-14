from fastapi.testclient import TestClient


def test_full_api_run_lifecycle_and_endpoints(client: TestClient) -> None:
    create_resp = client.post(
        "/api/v1/research/runs",
        json={
            "objective": "Compare LangGraph and CrewAI for enterprise adoption",
            "constraints": "Focus on governance and checkpointing",
            "output_format": "markdown",
            "workflow_mode": "multi_agent",
            "execute_immediately": True,
        },
    )
    assert create_resp.status_code == 201
    run = create_resp.json()
    run_id = run["id"]
    assert run["status"] == "COMPLETED"
    assert run["total_tokens"] > 0
    assert run["total_tool_calls"] > 0

    # List runs (pagination)
    list_resp = client.get("/api/v1/research/runs?limit=10&offset=0")
    assert list_resp.status_code == 200
    assert list_resp.json()["total"] >= 1

    # Detail
    detail = client.get(f"/api/v1/research/runs/{run_id}").json()
    assert len(detail["tasks"]) >= 2

    # Tasks, Evidence, Claims, Conflicts, Report, Trace
    tasks = client.get(f"/api/v1/research/runs/{run_id}/tasks").json()
    assert len(tasks) >= 2
    assert all(t["status"] == "COMPLETE" for t in tasks)

    ev_page = client.get(f"/api/v1/research/runs/{run_id}/evidence?limit=20").json()
    assert ev_page["total"] >= 1

    claims_page = client.get(f"/api/v1/research/runs/{run_id}/claims?limit=20").json()
    assert claims_page["total"] >= 1

    conflicts = client.get(f"/api/v1/research/runs/{run_id}/conflicts").json()
    assert isinstance(conflicts, list)

    report = client.get(f"/api/v1/research/runs/{run_id}/report").json()
    assert report["validation_status"] in {"VALID", "FLAGGED"}
    assert "## 1. Executive Summary" in report["content_markdown"]
    assert "[ev:" in report["content_markdown"]

    trace = client.get(f"/api/v1/research/runs/{run_id}/trace").json()
    assert len(trace["agent_executions"]) >= 5
    assert len(trace["tool_executions"]) >= 3
    assert len(trace["audit_events"]) >= 2

    # Feedback
    fb = client.post(
        f"/api/v1/research/runs/{run_id}/feedback",
        json={"rating": 5, "useful_evidence": True, "reason": "Well grounded"},
    )
    assert fb.status_code == 201
    assert fb.json()["rating"] == 5


def test_cancel_and_resume_workflow(client: TestClient) -> None:
    # Create queued run without immediate execution so it remains PENDING for cancel -> resume
    created = client.post(
        "/api/v1/research/runs",
        json={
            "objective": "Analyze Acme Cloud Corp FY2026 financials and risks",
            "execute_immediately": False,
            "enqueue_background": False,
        },
    )
    assert created.status_code == 201
    run_id = created.json()["id"]
    assert created.json()["status"] == "PENDING"

    cancelled = client.post(f"/api/v1/research/runs/{run_id}/cancel")
    assert cancelled.status_code == 200
    assert cancelled.json()["status"] == "CANCELLED"

    resumed = client.post(f"/api/v1/research/runs/{run_id}/resume")
    assert resumed.status_code == 200
    assert resumed.json()["status"] == "COMPLETED"


def test_not_found_returns_structured_404(client: TestClient) -> None:
    resp = client.get("/api/v1/research/runs/00000000-0000-0000-0000-000000000000")
    assert resp.status_code == 404
    body = resp.json()
    assert body["error"]["code"] == "HTTP_404"
    assert "request_id" in body["error"]
