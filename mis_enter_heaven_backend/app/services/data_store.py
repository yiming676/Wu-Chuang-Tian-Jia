import json
from pathlib import Path
from functools import lru_cache


DATA_DIR = Path(__file__).resolve().parents[1] / "data"
CASE_PATH = DATA_DIR / "cases_1140.jsonl"
STRATEGY_PATH = DATA_DIR / "strategies.json"
VALIDATION_PATH = DATA_DIR / "validation_report.json"


@lru_cache
def load_cases() -> list[dict]:
    cases: list[dict] = []
    with CASE_PATH.open("r", encoding="utf-8") as f:
        for line in f:
            if line.strip():
                cases.append(json.loads(line))
    return cases


@lru_cache
def load_strategies() -> dict:
    with STRATEGY_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)


@lru_cache
def load_validation_report() -> dict:
    if not VALIDATION_PATH.exists():
        return {}
    with VALIDATION_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)


def stats() -> dict:
    cases = load_cases()
    by_goal: dict[str, int] = {}
    by_target: dict[str, int] = {}
    by_scene: dict[str, int] = {}

    for item in cases:
        by_goal[item.get("goal", "未知")] = by_goal.get(item.get("goal", "未知"), 0) + 1
        by_target[item.get("target", "未知")] = by_target.get(item.get("target", "未知"), 0) + 1
        by_scene[item.get("scene", "未知")] = by_scene.get(item.get("scene", "未知"), 0) + 1

    return {
        "case_count": len(cases),
        "by_goal": by_goal,
        "by_target": by_target,
        "by_scene": by_scene,
        "validation_report": load_validation_report(),
    }
