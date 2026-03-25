import json
import requests
from typing import Any

from config import Settings


class OpenClawClient:
    def __init__(self, settings: Settings) -> None:
        self._settings = settings

    def query_agent(self, agent_id: str, user_text: str) -> str:
        if self._settings.openclaw_mock:
            return f"[MOCK] Agent {agent_id} would reply to: {user_text}"

        if not self._settings.openclaw_base_url:
            raise RuntimeError("OPENCLAW_BASE_URL is not set")

        url = f"{self._settings.openclaw_base_url.rstrip('/')}/agents/{agent_id}/query"
        headers: dict[str, str] = {"Content-Type": "application/json"}
        if self._settings.openclaw_api_key:
            headers["Authorization"] = f"Bearer {self._settings.openclaw_api_key}"

        payload = {"messages": [{"role": "user", "content": user_text}]}
        resp = requests.post(url, headers=headers, json=payload, timeout=self._settings.openclaw_timeout_s)
        resp.raise_for_status()
        return _extract_message_content(resp.json())


def _extract_message_content(data: dict[str, Any]) -> str:
    if "message" in data and isinstance(data["message"], dict):
        content = data["message"].get("content")
        if isinstance(content, str):
            return content

    if "content" in data and isinstance(data["content"], str):
        return data["content"]

    return json.dumps(data)
