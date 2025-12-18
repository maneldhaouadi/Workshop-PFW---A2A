import requests
import uuid
import json

BASE_URL = "http://127.0.0.1:8000/api/agent"

def test_discovery():
    response = requests.get(f"{BASE_URL}/info/")
    print(json.dumps(response.json(), indent=2, ensure_ascii=False))

def test_task_submission():
    payload = {
        "task_id": str(uuid.uuid4()),
        "sender_agent_id": "agent-client-test",
        "payload": {
            "content": """Django est un framework web Python de haut niveau
            qui encourage un développement rapide et propre."""
        }
    }

    response = requests.post(f"{BASE_URL}/tasks/", json=payload)
    print(json.dumps(response.json(), indent=2, ensure_ascii=False))

test_discovery()
test_task_submission()
