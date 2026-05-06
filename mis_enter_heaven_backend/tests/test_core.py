from fastapi.testclient import TestClient

from app.main import app, settings
from app.services.classifier import classify_strategy
from app.services.retriever import retrieve_cases


client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
    assert "default_provider" in response.json()


def test_models_endpoint_lists_providers():
    response = client.get("/models")
    assert response.status_code == 200
    data = response.json()
    assert data["default_provider"]
    assert data["default_model_tier"] in {"flash", "pro", "custom"}
    providers = {item["id"]: item for item in data["providers"]}
    assert providers["mock"]["configured"] is True
    assert "deepseek" in providers
    assert "openai" in providers
    assert "qwen" in providers
    assert "custom_openai_compatible" in providers


def test_classifier_refuse():
    result = classify_strategy("领导让我周末加班，但我没空，想拒绝。")
    assert result["goal"] == "拒绝"


def test_retrieve_cases():
    cases = retrieve_cases("领导让我周末加班，怎么拒绝更稳妥？", "职场", "领导", "拒绝", 3)
    assert len(cases) > 0
    assert cases[0].get("goal") == "拒绝"


def test_generate_mock_with_provider():
    response = client.post(
        "/generate",
        json={
            "text": "领导让我周末加班，但我已经有安排了，怎么拒绝？",
            "scene": "职场",
            "target": "领导",
            "goal": "拒绝",
            "provider": "mock",
            "model_tier": "flash",
        },
    )
    assert response.status_code == 200
    data = response.json()
    assert data["safe_version"]
    assert data["shandong_version"]
    assert data["advanced_version"]
    assert data["classification"]["goal"] == "拒绝"
    assert data["provider"] == "mock"
    assert data["model_tier"] == "flash"
    assert data["model_used"] == "mock"


def test_unconfigured_provider_returns_400(monkeypatch):
    monkeypatch.setattr(settings, "qwen_api_key", None)
    response = client.post(
        "/generate",
        json={
            "text": "帮我把这句话说得委婉一点。",
            "scene": "职场",
            "target": "同事",
            "provider": "qwen",
            "model_tier": "flash",
        },
    )
    assert response.status_code == 400
    assert "API Key" in response.json()["detail"]
