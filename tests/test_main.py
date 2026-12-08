from fastapi.testclient import TestClient 
from app.main import app 
client = TestClient(app) 
def test_health(): 
    r = client.get('/health') 
    assert r.status_code == 200 and r.json()['status'] == 'ok' 
def test_tasks(): 
    r = client.post('/tasks/', json={'title': 'Test', 'description': 'CI'}) 
    assert r.status_code == 200 and r.json()['title'] == 'Test' 
    assert len(client.get('/tasks/').json()) >= 1
