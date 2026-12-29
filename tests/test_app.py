from fastapi.testclient import TestClient
from backend.main import app

c = TestClient(app)

def test_data():
    assert c.get("/api/data").json()["kpis"][1] == 5000

def test_routing():
    r = c.post("/api/ask", json={"question": "Which product generated the highest revenue?"}).json()
    assert r["agents"] == ["analyst"] and "Cooler" in r["answer"]

def test_unsupported():
    r = c.post("/api/ask", json={"question": "Who is the CEO?"}).json()
    assert "enough information" in r["answer"]
