import json
import requests

BASE_URL = "http://127.0.0.1:8000"

payload = {
    "text": "领导问我这个方案为什么还没做完，我该怎么回？",
    "scene": "职场",
    "target": "领导",
    "goal": "解释",
    "top_k": 5,
    "model_tier": "flash",
}

resp = requests.post(f"{BASE_URL}/generate", json=payload, timeout=120)
print(json.dumps(resp.json(), ensure_ascii=False, indent=2))
