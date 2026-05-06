from typing import Any, Literal

from pydantic import BaseModel, Field


Goal = Literal[
    "拒绝",
    "催促",
    "解释",
    "道歉",
    "求人",
    "汇报",
    "回应夸奖",
    "表达异议",
    "争取资源",
    "请假",
    "安抚情绪",
    "谈价还价",
    "普通回复",
]

Scene = Literal["职场", "生活", "饭局", "求职", "家庭", "商业", "社交"]
Target = Literal["领导", "同事", "客户", "甲方", "合作方", "亲戚", "朋友", "对象", "面试官", "老师", "其他"]
ModelTier = Literal["flash", "pro", "custom"]


class ReplyRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=1000, description="原始表达或待回复场景")
    scene: Scene = Field(default="职场", description="使用场景")
    target: Target = Field(default="领导", description="沟通对象")
    goal: Goal | None = Field(default=None, description="表达目标；为空时后端自动分类")
    situation: str | None = Field(default=None, max_length=120, description="补充处境")
    top_k: int = Field(default=5, ge=1, le=10, description="检索相似案例数量")
    provider: str | None = Field(default=None, max_length=80, description="模型供应商；为空时使用后端默认配置")
    model_tier: ModelTier | None = Field(default=None, description="flash / pro / custom")
    model: str | None = Field(default=None, max_length=160, description="自定义模型 ID，通常配合 model_tier=custom 使用")


class MatchedCase(BaseModel):
    id: str
    score: float
    scene: str | None = None
    target: str | None = None
    goal: str | None = None
    risk_type: str | None = None
    user_input: str | None = None
    strategy: str | None = None
    safe_reply: str | None = None
    shandong_reply: str | None = None
    advanced_reply: str | None = None


class ClassificationResult(BaseModel):
    goal: str
    risk_type: str
    strategy_id: str | None = None
    confidence: float
    matched_keywords: list[str] = []


class ReplyResponse(BaseModel):
    risk_score: int
    risk_reason: str
    strategy: str
    safe_version: str
    shandong_version: str
    advanced_version: str
    recommended: Literal["safe_version", "shandong_version", "advanced_version"]
    usage_tip: str
    classification: ClassificationResult
    matched_cases: list[MatchedCase]
    quality_pass: bool
    quality_issues: list[str] = []
    provider: str
    model_tier: str | None = None
    model_used: str | None = None
    raw: dict[str, Any] | None = None


class CaseSearchRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=1000)
    scene: str = "职场"
    target: str = "领导"
    goal: str | None = None
    top_k: int = Field(default=5, ge=1, le=20)


class ModelProviderInfo(BaseModel):
    id: str
    name: str
    type: str
    configured: bool
    base_url: str | None = None
    models: dict[str, str]


class ModelInfo(BaseModel):
    default_provider: str
    default_model_tier: str
    providers: list[ModelProviderInfo]
