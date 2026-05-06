from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware

from app.config import get_settings
from app.schemas import CaseSearchRequest, ModelInfo, ReplyRequest, ReplyResponse
from app.services.classifier import classify_strategy
from app.services.data_store import stats
from app.services.llm_client import ProviderConfigError, call_llm_json, get_provider_options
from app.services.prompt_builder import build_generation_prompt
from app.services.quality_evaluator import evaluate_quality
from app.services.retriever import retrieve_cases, to_public_matched_case

settings = get_settings()
PROJECT_ROOT = Path(__file__).resolve().parents[2]
FRONTEND_DIR = PROJECT_ROOT / "mis_enter_heaven_frontend"
FRONTEND_ENTRY = FRONTEND_DIR / "code.html"

app = FastAPI(
    title=settings.app_name,
    version="1.2.0",
    description="误闯天家：中文人情世故表达优化 API，支持本地 mock 与 OpenAI-compatible 多模型供应商。",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

if FRONTEND_DIR.exists():
    app.mount("/assets", StaticFiles(directory=FRONTEND_DIR), name="assets")


@app.get("/")
def root():
    if FRONTEND_ENTRY.exists():
        return FileResponse(FRONTEND_ENTRY)
    return api_info()


@app.get("/api/info")
def api_info():
    return {
        "name": settings.app_name,
        "version": "1.2.0",
        "docs": "/docs",
        "health": "/health",
        "default_provider": settings.llm_provider,
        "models": "/models",
    }


@app.get("/health")
def health():
    return {"status": "ok", "default_provider": settings.llm_provider}


@app.get("/models", response_model=ModelInfo)
def get_models():
    return {
        "default_provider": settings.llm_provider,
        "default_model_tier": settings.default_model_tier,
        "providers": get_provider_options(settings),
    }


@app.get("/stats")
def get_stats():
    return stats()


@app.post("/search_cases")
def search_cases(req: CaseSearchRequest):
    cases = retrieve_cases(
        text=req.text,
        scene=req.scene,
        target=req.target,
        goal=req.goal,
        top_k=req.top_k,
    )
    return {"cases": [to_public_matched_case(c) for c in cases]}


@app.post("/generate", response_model=ReplyResponse)
def generate_reply(req: ReplyRequest):
    try:
        classified = classify_strategy(req.text, req.goal)
        goal = classified["goal"]
        risk_type = classified["risk_type"]

        matched_cases = retrieve_cases(
            text=req.text,
            scene=req.scene,
            target=req.target,
            goal=goal,
            top_k=req.top_k or settings.top_k_cases,
        )

        prompt = build_generation_prompt(
            text=req.text,
            scene=req.scene,
            target=req.target,
            goal=goal,
            risk_type=risk_type,
            situation=req.situation,
            matched_cases=matched_cases,
        )

        generated, used_provider, used_tier, used_model = call_llm_json(
            settings=settings,
            prompt=prompt,
            text=req.text,
            goal=goal,
            risk_type=risk_type,
            matched_cases=matched_cases,
            provider=req.provider,
            model_tier=req.model_tier,
            model=req.model,
        )

        evaluated = evaluate_quality(generated)

        return {
            **evaluated,
            "classification": classified,
            "matched_cases": [to_public_matched_case(c) for c in matched_cases],
            "provider": used_provider,
            "model_tier": used_tier,
            "model_used": used_model,
            "raw": None,
        }

    except ProviderConfigError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
