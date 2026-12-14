from fastapi.testclient import TestClient
import pytest
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from main import AI_MAX_TOKENS_DEFAULT, app, parse_ai_max_tokens

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert "database" in data

def test_feature_flags():
    response = client.get("/feature-flags")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    flags = {f["flag"] for f in data}
    assert "chat_ia" in flags


def test_ai_max_tokens_default_and_valid_range():
    assert parse_ai_max_tokens(None) == AI_MAX_TOKENS_DEFAULT
    assert parse_ai_max_tokens("1") == 1
    assert parse_ai_max_tokens("8192") == 8192
    assert parse_ai_max_tokens("32768") == 32768


@pytest.mark.parametrize("value", ["0", "-1", "32769", "1.5", "invalid"])
def test_ai_max_tokens_rejects_invalid_values(value):
    with pytest.raises(ValueError):
        parse_ai_max_tokens(value)
