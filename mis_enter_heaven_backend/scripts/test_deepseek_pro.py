import json
import requests

BASE_URL = "http://127.0.0.1:8000"

payload = {
    "text": "客户一直压价，我不想降价太多，但又不想丢单，怎么回？",
    "scene": "商业",
    "target": "客户",
    "goal": "谈价还价",
    "top_k": 5,
    "model_tier": "pro",
}

resp = requests.post(f"{BASE_URL}/generate", json=payload, timeout=120)
print(json.dumps(resp.json(), ensure_ascii=False, indent=2))
