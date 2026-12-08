from fastapi.testclient import TestClient
from app.main import app
client = TestClient(app)
def test_health():
    r = client.get("/health")
    assert r.status_code == 200 and r.json()["status"] == "ok"
def test_tasks_priority():
    r = client.post("/tasks/", json={"title": "Urgent", "priority": "high"})
    assert r.status_code == 200 and r.json()["priority"] == "high"
    assert len(client.get("/tasks/").json()) >= 1
def test_complete_and_delete():
    r = client.post("/tasks/", json={"title": "Temp"}).json()
    tid = r.get("id")
    assert client.patch(f"/tasks/{tid}/complete").json()["completed"] is True
    assert client.delete(f"/tasks/{tid}").status_code == 200
def test_stats():
    r = client.get("/stats")
    assert r.status_code == 200 and "total" in r.json()
