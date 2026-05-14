import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
from fastapi.testclient import TestClient
from app import app

client = TestClient(app)


class TestApiHealth:
    def test_health_check(self):
        response = client.get("/api/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "ok"
        assert "service" in data


class TestApiChat:
    def test_chat_endpoint_streaming(self):
        response = client.post(
            "/api/chat",
            json={"message": "你好", "session_id": "test-session-001"},
        )
        assert response.status_code == 200
        assert "text/event-stream" in response.headers["content-type"]

    def test_chat_with_empty_message(self):
        response = client.post(
            "/api/chat",
            json={"message": "", "session_id": "test-session-002"},
        )
        # FastAPI validates via Pydantic, empty string is still valid
        assert response.status_code == 200

    def test_chat_auto_session_id(self):
        response = client.post(
            "/api/chat",
            json={"message": "你好"},
        )
        assert response.status_code == 200

    def test_clear_conversation(self):
        response = client.delete("/api/chat/test-session-to-clear")
        assert response.status_code == 200
        assert response.json()["status"] == "ok"
