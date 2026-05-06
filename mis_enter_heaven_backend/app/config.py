from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "误闯天家后端"
    app_env: str = "dev"

    # Default provider used when the request does not pass provider.
    llm_provider: str = "mock"

    # OpenAI / generic OpenAI-compatible provider.
    openai_api_key: str | None = None
    openai_base_url: str = "https://api.openai.com/v1"
    openai_flash_model: str = "gpt-4o-mini"
    openai_pro_model: str = "gpt-4o"

    # Backward-compatible single model fallback used by old .env files.
    llm_model: str = "gpt-4o-mini"

    # DeepSeek.
    deepseek_api_key: str | None = None
    deepseek_base_url: str = "https://api.deepseek.com"
    deepseek_flash_model: str = "deepseek-chat"
    deepseek_pro_model: str = "deepseek-reasoner"

    # Tongyi Qianwen / DashScope compatible mode.
    qwen_api_key: str | None = None
    qwen_base_url: str = "https://dashscope.aliyuncs.com/compatible-mode/v1"
    qwen_flash_model: str = "qwen-turbo"
    qwen_pro_model: str = "qwen-plus"

    # Kimi / Moonshot.
    kimi_api_key: str | None = None
    kimi_base_url: str = "https://api.moonshot.cn/v1"
    kimi_flash_model: str = "moonshot-v1-8k"
    kimi_pro_model: str = "moonshot-v1-32k"

    # Zhipu GLM.
    zhipu_api_key: str | None = None
    zhipu_base_url: str = "https://open.bigmodel.cn/api/paas/v4"
    zhipu_flash_model: str = "glm-4-flash"
    zhipu_pro_model: str = "glm-4-plus"

    # SiliconFlow.
    siliconflow_api_key: str | None = None
    siliconflow_base_url: str = "https://api.siliconflow.cn/v1"
    siliconflow_flash_model: str = "Qwen/Qwen2.5-7B-Instruct"
    siliconflow_pro_model: str = "Qwen/Qwen2.5-72B-Instruct"

    # OpenRouter.
    openrouter_api_key: str | None = None
    openrouter_base_url: str = "https://openrouter.ai/api/v1"
    openrouter_flash_model: str = "openai/gpt-4o-mini"
    openrouter_pro_model: str = "openai/gpt-4o"

    # Any other OpenAI-compatible service, including local gateways.
    custom_openai_compatible_api_key: str | None = None
    custom_openai_compatible_base_url: str = "http://127.0.0.1:11434/v1"
    custom_openai_compatible_flash_model: str = "qwen2.5:7b"
    custom_openai_compatible_pro_model: str = "qwen2.5:14b"

    # flash | pro | custom
    default_model_tier: str = "flash"
    llm_temperature: float = 0.35
    llm_max_tokens: int = 1600
    llm_json_mode: bool = True

    top_k_cases: int = 5
    quality_rewrite_on_fail: bool = False

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()
