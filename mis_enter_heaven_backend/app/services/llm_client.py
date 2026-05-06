from typing import Any

from app.config import Settings
from app.services.json_utils import extract_json_object


SUPPORTED_MODEL_TIERS = {"flash", "pro", "custom"}
PROVIDER_ALIASES = {
    "openai_compatible": "openai",
    "custom": "custom_openai_compatible",
}


class ProviderConfigError(ValueError):
    """Raised when a requested model provider is unsupported or not configured."""


def normalize_model_tier(model_tier: str | None, settings: Settings) -> str:
    tier = (model_tier or settings.default_model_tier or "flash").lower().strip()
    if tier not in SUPPORTED_MODEL_TIERS:
        raise ProviderConfigError(f"不支持的 model_tier：{model_tier}，可选 flash / pro / custom")
    return tier


def normalize_provider(provider: str | None, settings: Settings) -> str:
    selected = (provider or settings.llm_provider or "mock").lower().strip()
    return PROVIDER_ALIASES.get(selected, selected)


def _provider_rows(settings: Settings) -> list[dict[str, Any]]:
    return [
        {
            "id": "mock",
            "name": "Mock 本地演示",
            "type": "mock",
            "api_key": "mock",
            "base_url": None,
            "models": {"flash": "mock", "pro": "mock", "custom": "mock"},
        },
        {
            "id": "openai",
            "name": "OpenAI",
            "type": "openai-compatible",
            "api_key": settings.openai_api_key,
            "base_url": settings.openai_base_url,
            "models": {
                "flash": settings.openai_flash_model or settings.llm_model,
                "pro": settings.openai_pro_model or settings.llm_model,
                "custom": settings.llm_model,
            },
        },
        {
            "id": "deepseek",
            "name": "DeepSeek",
            "type": "openai-compatible",
            "api_key": settings.deepseek_api_key,
            "base_url": settings.deepseek_base_url,
            "models": {
                "flash": settings.deepseek_flash_model,
                "pro": settings.deepseek_pro_model,
                "custom": settings.deepseek_flash_model,
            },
        },
        {
            "id": "qwen",
            "name": "通义千问",
            "type": "openai-compatible",
            "api_key": settings.qwen_api_key,
            "base_url": settings.qwen_base_url,
            "models": {
                "flash": settings.qwen_flash_model,
                "pro": settings.qwen_pro_model,
                "custom": settings.qwen_flash_model,
            },
        },
        {
            "id": "kimi",
            "name": "Kimi",
            "type": "openai-compatible",
            "api_key": settings.kimi_api_key,
            "base_url": settings.kimi_base_url,
            "models": {
                "flash": settings.kimi_flash_model,
                "pro": settings.kimi_pro_model,
                "custom": settings.kimi_flash_model,
            },
        },
        {
            "id": "zhipu",
            "name": "智谱 GLM",
            "type": "openai-compatible",
            "api_key": settings.zhipu_api_key,
            "base_url": settings.zhipu_base_url,
            "models": {
                "flash": settings.zhipu_flash_model,
                "pro": settings.zhipu_pro_model,
                "custom": settings.zhipu_flash_model,
            },
        },
        {
            "id": "siliconflow",
            "name": "硅基流动",
            "type": "openai-compatible",
            "api_key": settings.siliconflow_api_key,
            "base_url": settings.siliconflow_base_url,
            "models": {
                "flash": settings.siliconflow_flash_model,
                "pro": settings.siliconflow_pro_model,
                "custom": settings.siliconflow_flash_model,
            },
        },
        {
            "id": "openrouter",
            "name": "OpenRouter",
            "type": "openai-compatible",
            "api_key": settings.openrouter_api_key,
            "base_url": settings.openrouter_base_url,
            "models": {
                "flash": settings.openrouter_flash_model,
                "pro": settings.openrouter_pro_model,
                "custom": settings.openrouter_flash_model,
            },
        },
        {
            "id": "custom_openai_compatible",
            "name": "自定义 OpenAI-compatible",
            "type": "openai-compatible",
            "api_key": settings.custom_openai_compatible_api_key,
            "base_url": settings.custom_openai_compatible_base_url,
            "models": {
                "flash": settings.custom_openai_compatible_flash_model,
                "pro": settings.custom_openai_compatible_pro_model,
                "custom": settings.custom_openai_compatible_flash_model,
            },
        },
    ]


def get_provider_options(settings: Settings) -> list[dict[str, Any]]:
    providers = []
    for row in _provider_rows(settings):
        providers.append(
            {
                "id": row["id"],
                "name": row["name"],
                "type": row["type"],
                "configured": row["id"] == "mock" or bool(row.get("api_key")),
                "base_url": row.get("base_url"),
                "models": row["models"],
            }
        )
    return providers


def _get_provider_row(settings: Settings, provider: str | None) -> dict[str, Any]:
    provider_id = normalize_provider(provider, settings)
    for row in _provider_rows(settings):
        if row["id"] == provider_id:
            return row
    supported = ", ".join(row["id"] for row in _provider_rows(settings))
    raise ProviderConfigError(f"不支持的 provider：{provider_id}，可选 {supported}")


def resolve_model(settings: Settings, provider: str | None = None, model_tier: str | None = None, model: str | None = None) -> tuple[str, str, str]:
    row = _get_provider_row(settings, provider)
    tier = normalize_model_tier(model_tier, settings)
    if model:
        return row["id"], tier, model.strip()
    return row["id"], tier, row["models"][tier]


def _mock_generate(
    *,
    text: str,
    goal: str,
    risk_type: str,
    matched_cases: list[dict],
) -> dict[str, Any]:
    best = matched_cases[0] if matched_cases else {}

    safe = best.get("safe_reply") or "我理解这件事需要尽快推进，不过我这边目前确实排不开。为了不耽误整体进度，我建议先确认最关键的一步，我可以把我能支持的部分整理出来。"
    shandong = best.get("shandong_reply") or "这事我明白重要性。我这边现在直接接下来会影响结果质量，不如我先把能配合的边界说清楚，再给一个可落地的替代方案，保证事情往前走。"
    advanced = best.get("advanced_reply") or "我先把情况对齐一下：这件事我愿意配合推进，但当前时间和资源不允许我完整承接。为了对结果负责，我建议拆成优先级最高的一段先处理，其余部分再协调安排。"

    return {
        "risk_score": int(best.get("risk_score") or 68),
        "risk_reason": f"原表达容易触发「{risk_type}」的感受，需要补上理解、边界和替代方案。",
        "strategy": best.get("strategy") or "先承认对方诉求，再说明客观限制，最后给出可执行的替代方案或下一步。",
        "safe_version": safe,
        "shandong_version": shandong,
        "advanced_version": advanced,
        "recommended": "shandong_version" if goal in {"拒绝", "解释", "求人", "安抚情绪"} else "advanced_version",
        "usage_tip": best.get("usage_tip") or "如果对方情绪较强，先用安全版；需要既稳又有分量时，优先使用推荐版本。",
    }


def _build_openai_client(settings: Settings, provider: str):
    from openai import OpenAI

    row = _get_provider_row(settings, provider)
    if row["id"] == "mock":
        raise ProviderConfigError("mock provider does not use an OpenAI client")

    api_key = row.get("api_key")
    if not api_key:
        raise ProviderConfigError(f"{row['name']} 未配置 API Key，请在后端 .env 中设置对应的 *_API_KEY")

    return OpenAI(api_key=api_key, base_url=row["base_url"])


def _chat_completion(client, *, settings: Settings, model_id: str, prompt: str):
    kwargs = {
        "model": model_id,
        "messages": [
            {
                "role": "system",
                "content": "你是一个精通中文人情世故表达的助手。只输出合法 JSON，不要 Markdown，不要解释。",
            },
            {"role": "user", "content": prompt},
        ],
        "temperature": settings.llm_temperature,
        "max_tokens": settings.llm_max_tokens,
    }

    if settings.llm_json_mode:
        kwargs["response_format"] = {"type": "json_object"}

    try:
        return client.chat.completions.create(**kwargs)
    except Exception:
        if "response_format" in kwargs:
            kwargs.pop("response_format", None)
            return client.chat.completions.create(**kwargs)
        raise


def call_llm_json(
    *,
    settings: Settings,
    prompt: str,
    text: str,
    goal: str,
    risk_type: str,
    matched_cases: list[dict],
    provider: str | None = None,
    model_tier: str | None = None,
    model: str | None = None,
) -> tuple[dict[str, Any], str, str, str]:
    provider_id, tier, model_id = resolve_model(settings, provider, model_tier, model)

    if provider_id == "mock":
        return (
            _mock_generate(
                text=text,
                goal=goal,
                risk_type=risk_type,
                matched_cases=matched_cases,
            ),
            provider_id,
            tier,
            "mock",
        )

    client = _build_openai_client(settings, provider_id)
    completion = _chat_completion(client, settings=settings, model_id=model_id, prompt=prompt)
    content = completion.choices[0].message.content or ""
    return extract_json_object(content), provider_id, tier, model_id
