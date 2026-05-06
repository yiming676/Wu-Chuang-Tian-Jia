import json
import re
from typing import Any


def extract_json_object(text: str) -> dict[str, Any]:
    """尽量从 LLM 输出中解析 JSON 对象。"""
    text = text.strip()
    if not text:
        raise ValueError("LLM 返回为空")

    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass

    # 兼容 ```json ... ``` 或多余解释。
    fenced = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", text, flags=re.S)
    if fenced:
        return json.loads(fenced.group(1))

    start = text.find("{")
    end = text.rfind("}")
    if start >= 0 and end > start:
        return json.loads(text[start : end + 1])

    raise ValueError("无法从 LLM 输出中解析 JSON")
