"""The site can call the API from a browser, and the model can be changed."""

import pytest
from fastapi.testclient import TestClient

from app.api.endpoints import get_llm_provider
from app.core.config import DEFAULT_GEMINI_MODEL, Settings
from app.main import app


@pytest.mark.parametrize(
    "origin, allowed",
    [
        ("https://cag-portfolio.vercel.app", True),
        ("http://localhost:5173", True),
        ("http://127.0.0.1:3000", True),
        ("https://localhost.example.com", False),
        ("https://other.vercel.app", False),
    ],
)
def test_which_sites_may_call_the_api(origin, allowed):
    response = TestClient(app).options(
        "/cag",
        headers={"Origin": origin, "Access-Control-Request-Method": "POST"},
    )
    assert (response.headers.get("access-control-allow-origin") == origin) is allowed


def test_the_model_comes_from_the_settings():
    default = get_llm_provider(Settings(google_api_key="x"))
    other = get_llm_provider(Settings(google_api_key="x", gemini_model="gemini-x"))
    assert default.model.model_name == f"models/{DEFAULT_GEMINI_MODEL}"
    assert other.model.model_name == "models/gemini-x"
