import json
import requests


BASE_URL = "http://127.0.0.1:8000"

payload = {
    "text": "领导让我周末加班，但我不想去，怎么回？",
    "scene": "职场",
    "target": "领导",
    "goal": "拒绝",
    "situation": "周末已经有安排，但不想显得不配合",
    "top_k": 5,
    "model_tier": "flash",
}

resp = requests.post(f"{BASE_URL}/generate", json=payload, timeout=60)
print("status:", resp.status_code)
print(json.dumps(resp.json(), ensure_ascii=False, indent=2))
