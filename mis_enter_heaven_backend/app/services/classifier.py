from app.services.data_store import load_strategies


KEYWORDS: dict[str, list[str]] = {
    "拒绝": ["不想", "不去", "不行", "做不了", "没空", "不方便", "拒绝", "算了", "不参加", "来不了"],
    "催促": ["怎么还没", "赶紧", "快点", "尽快", "不是说好", "什么时候给", "催", "还没发", "进度"],
    "解释": ["不是我的问题", "不关我事", "跟我没关系", "我不知道", "不是我负责", "我没接到", "说明一下"],
    "道歉": ["抱歉", "不好意思", "忘了", "搞错了", "来不及", "没做好", "失误", "晚了"],
    "求人": ["帮我", "能不能", "麻烦你", "拜托", "方便帮", "求你", "帮忙"],
    "汇报": ["完成了", "做完了", "汇报", "进展", "目前情况", "阶段性", "结果"],
    "回应夸奖": ["谢谢夸奖", "过奖", "哪里哪里", "您太客气", "夸我"],
    "表达异议": ["我不同意", "不太对", "不是这样", "有问题", "我觉得不合理", "异议"],
    "争取资源": ["需要人", "需要预算", "资源不够", "能不能给", "申请", "支持一下"],
    "请假": ["请假", "休息", "病假", "家里有事", "今天去不了", "明天不来"],
    "安抚情绪": ["别生气", "别急", "冷静", "你先别", "不是那个意思", "误会"],
    "谈价还价": ["太贵", "便宜点", "优惠", "价格", "预算有限", "报价", "打折"],
}


RISK_TYPE_MAP: dict[str, str] = {
    "拒绝": "显得不配合或生硬拒绝",
    "催促": "显得咄咄逼人或质问对方",
    "解释": "像是在推责或甩锅",
    "道歉": "显得敷衍或没有补救动作",
    "求人": "显得理所当然或给对方压力",
    "汇报": "显得只有结果、没有重点和风险意识",
    "回应夸奖": "显得假客气或不会接话",
    "表达异议": "显得顶撞或否定对方",
    "争取资源": "显得只提要求、不考虑整体",
    "请假": "显得不负责或临时撂挑子",
    "安抚情绪": "显得敷衍、压制对方情绪",
    "谈价还价": "显得压价生硬或不尊重对方价值",
    "普通回复": "表达不够圆滑，可能缺少台阶和边界",
}


def classify_strategy(text: str, goal: str | None = None) -> dict:
    strategies = load_strategies()

    if goal:
        item = strategies.get(goal, {})
        return {
            "goal": goal,
            "risk_type": item.get("risk_type") or RISK_TYPE_MAP.get(goal, "表达风险不明确"),
            "strategy_id": item.get("strategy_id"),
            "confidence": 1.0,
            "matched_keywords": [],
        }

    text_lower = text.lower()
    best_goal = "普通回复"
    best_score = 0
    matched: list[str] = []

    for candidate_goal, words in KEYWORDS.items():
        score = 0
        local_matched: list[str] = []
        for word in words:
            if word.lower() in text_lower:
                score += len(word)
                local_matched.append(word)
        if score > best_score:
            best_score = score
            best_goal = candidate_goal
            matched = local_matched

    item = strategies.get(best_goal, {})
    confidence = min(0.95, 0.35 + best_score / 20) if best_score else 0.35

    return {
        "goal": best_goal,
        "risk_type": item.get("risk_type") or RISK_TYPE_MAP.get(best_goal, "表达风险不明确"),
        "strategy_id": item.get("strategy_id"),
        "confidence": round(confidence, 2),
        "matched_keywords": matched,
    }
