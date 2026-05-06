from functools import lru_cache
from typing import Any

from app.services.data_store import load_cases

try:
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.metrics.pairwise import cosine_similarity
except Exception:  # pragma: no cover
    TfidfVectorizer = None
    cosine_similarity = None


def _case_to_text(case: dict[str, Any]) -> str:
    fields = [
        case.get("scene", ""),
        case.get("target", ""),
        case.get("goal", ""),
        case.get("risk_type", ""),
        case.get("strategy", ""),
        case.get("user_input", ""),
        case.get("situation", ""),
        case.get("safe_reply", ""),
        case.get("shandong_reply", ""),
        case.get("advanced_reply", ""),
        " ".join(case.get("tags", []) or []),
    ]
    return " ".join(str(x) for x in fields if x)


@lru_cache
def _build_index():
    cases = load_cases()
    docs = [_case_to_text(c) for c in cases]

    if TfidfVectorizer is None:
        return cases, None, None

    # 中文不分词时，字符级 ngram 更稳；适合短句相似检索。
    vectorizer = TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 4), min_df=1)
    matrix = vectorizer.fit_transform(docs)
    return cases, vectorizer, matrix


def retrieve_cases(
    text: str,
    scene: str = "职场",
    target: str = "领导",
    goal: str | None = None,
    top_k: int = 5,
) -> list[dict]:
    cases, vectorizer, matrix = _build_index()

    query = " ".join([text, scene or "", target or "", goal or ""])

    scored: list[tuple[float, dict]] = []

    if vectorizer is not None and matrix is not None and cosine_similarity is not None:
        qv = vectorizer.transform([query])
        sims = cosine_similarity(qv, matrix).flatten()
    else:
        sims = [0.0] * len(cases)

    for idx, case in enumerate(cases):
        score = float(sims[idx])

        # 元数据强加权，避免只按文字相似找到错误人际关系。
        if scene and case.get("scene") == scene:
            score += 0.25
        if target and case.get("target") == target:
            score += 0.25
        if goal and case.get("goal") == goal:
            score += 0.35

        scored.append((score, case))

    scored.sort(key=lambda x: x[0], reverse=True)

    results = []
    for score, case in scored[:top_k]:
        item = dict(case)
        item["_score"] = round(float(score), 4)
        results.append(item)
    return results


def to_public_matched_case(case: dict) -> dict:
    return {
        "id": case.get("id", ""),
        "score": case.get("_score", 0.0),
        "scene": case.get("scene"),
        "target": case.get("target"),
        "goal": case.get("goal"),
        "risk_type": case.get("risk_type"),
        "user_input": case.get("user_input"),
        "strategy": case.get("strategy"),
        "safe_reply": case.get("safe_reply"),
        "shandong_reply": case.get("shandong_reply"),
        "advanced_reply": case.get("advanced_reply"),
    }
