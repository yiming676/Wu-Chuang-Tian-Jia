from copy import deepcopy


BANNED_WORDS = [
    "领导英明",
    "高瞻远瞩",
    "肝脑涂地",
    "您说得都对",
    "小的明白",
    "赴汤蹈火",
    "万死不辞",
    "小人",
]

BAD_PATTERNS = [
    "我一定全部",
    "绝对没问题",
    "保证所有",
    "都是我的错",
    "都怪我",
    "完全是我的问题",
]

TOO_DIRECT_PATTERNS = [
    "不关我事",
    "跟我没关系",
    "你怎么还没",
    "赶紧",
    "我不想",
]


def evaluate_quality(result: dict) -> dict:
    data = deepcopy(result)
    texts = {
        "safe_version": data.get("safe_version", ""),
        "shandong_version": data.get("shandong_version", ""),
        "advanced_version": data.get("advanced_version", ""),
    }

    issues: list[str] = []

    for field, text in texts.items():
        if not isinstance(text, str) or len(text.strip()) < 10:
            issues.append(f"{field} 过短或为空")

        for word in BANNED_WORDS:
            if word in text:
                issues.append(f"{field} 存在油腻表达：{word}")

        for pattern in BAD_PATTERNS:
            if pattern in text:
                issues.append(f"{field} 可能过度承诺或过度卑微：{pattern}")

        for pattern in TOO_DIRECT_PATTERNS:
            if pattern in text:
                issues.append(f"{field} 保留了过于直接的表达：{pattern}")

    recommended = data.get("recommended")
    if recommended not in {"safe_version", "shandong_version", "advanced_version"}:
        issues.append("recommended 字段不合法")
        data["recommended"] = "safe_version"

    try:
        score = int(data.get("risk_score", 60))
        data["risk_score"] = max(0, min(100, score))
    except Exception:
        issues.append("risk_score 不是整数")
        data["risk_score"] = 60

    required_fields = [
        "risk_reason",
        "strategy",
        "safe_version",
        "shandong_version",
        "advanced_version",
        "usage_tip",
    ]
    for field in required_fields:
        if not data.get(field):
            issues.append(f"缺少字段：{field}")

    data["quality_pass"] = len(issues) == 0
    data["quality_issues"] = issues
    return data
