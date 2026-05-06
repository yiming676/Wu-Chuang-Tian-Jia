import json
from app.services.data_store import load_strategies


def build_generation_prompt(
    *,
    text: str,
    scene: str,
    target: str,
    goal: str,
    risk_type: str,
    situation: str | None,
    matched_cases: list[dict],
) -> str:
    strategies = load_strategies()
    strategy = strategies.get(goal, {})

    compact_cases = []
    for case in matched_cases:
        compact_cases.append(
            {
                "id": case.get("id"),
                "scene": case.get("scene"),
                "target": case.get("target"),
                "goal": case.get("goal"),
                "risk_type": case.get("risk_type"),
                "strategy": case.get("strategy"),
                "user_input": case.get("user_input"),
                "safe_reply": case.get("safe_reply"),
                "shandong_reply": case.get("shandong_reply"),
                "advanced_reply": case.get("advanced_reply"),
            }
        )

    return f"""
你是《误闯天家》AI 嘴替系统，任务是把用户在职场/生活中不好说、容易得罪人、不够体面的话，改写成可直接发送的高情商回复。

核心原则：
1. 给对方面子，但不拍马屁；
2. 保住用户边界，但不生硬顶撞；
3. 先接住情绪/需求，再说明事实，再给方案；
4. 不甩锅、不阴阳怪气、不油腻、不卑微；
5. 回复要自然，像真实中文聊天，不要像公文模板；
6. “山东版”不是方言，不要写土味口音；它代表热情、会接话、懂分寸、给台阶、会补台。

用户原话：
{text}

补充背景：
{situation or "无"}

场景：{scene}
对方身份：{target}
用户目的：{goal}
风险类型：{risk_type}

策略库：
{json.dumps(strategy, ensure_ascii=False, indent=2)}

相似案例：
{json.dumps(compact_cases, ensure_ascii=False, indent=2)}

请严格输出 JSON，不要 Markdown，不要解释，不要输出 JSON 以外内容。格式如下：
{{
  "risk_score": 0到100的整数,
  "risk_reason": "原话危险在哪里，30字以内",
  "strategy": "本次采用的沟通策略，50字以内",
  "safe_version": "稳妥版回复，80到160字",
  "shandong_version": "山东版回复，80到180字",
  "advanced_version": "高段位版回复，80到180字",
  "recommended": "safe_version 或 shandong_version 或 advanced_version",
  "usage_tip": "什么情况下用哪个版本，60字以内"
}}

硬性禁令：
- 不得出现：领导英明、高瞻远瞩、肝脑涂地、万死不辞、赴汤蹈火、小的明白。
- 不得过度承诺：我一定全部搞定、绝对没问题、保证所有。
- 不得把责任全部揽到用户身上。
- 不得生成方言腔。
""".strip()
