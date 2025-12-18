import requests
import uuid

URL = "http://127.0.0.1:8000/api/agent/tasks/"
TEXTE = "L'intelligence artificielle générative est une rupture majeure."

payload = {
    "task_id": str(uuid.uuid4()),
    "sender_agent_id": "cli-test-agent",
    "payload": {
        "content": TEXTE
    }
}

resp = requests.post(URL, json=payload)
print(resp.json())
