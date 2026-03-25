import os
from dataclasses import dataclass


def _required(name: str) -> str:
    value = os.getenv(name)
    if value is None or value == "":
        raise RuntimeError(f"Missing required env var: {name}")
    return value


def _optional(name: str, default: str | None = None) -> str | None:
    value = os.getenv(name)
    if value is None or value == "":
        return default
    return value


@dataclass(frozen=True)
class Settings:
    telegram_bot_token: str
    caregiver_chat_id: str
    parent_chat_id: str
    openclaw_base_url: str | None
    openclaw_api_key: str | None
    parent_agent_id: str
    caregiver_agent_id: str
    openclaw_timeout_s: int
    openclaw_mock: bool


def load_settings() -> Settings:
    openclaw_mock = _optional("OPENCLAW_MOCK", "false").lower() == "true"

    openclaw_base_url = _optional("OPENCLAW_BASE_URL")
    if not openclaw_mock and not openclaw_base_url:
        raise RuntimeError("OPENCLAW_BASE_URL is required unless OPENCLAW_MOCK=true")

    return Settings(
        telegram_bot_token=_required("TELEGRAM_BOT_TOKEN"),
        caregiver_chat_id=_required("CAREGIVER_CHAT_ID"),
        parent_chat_id=_required("PARENT_CHAT_ID"),
        openclaw_base_url=openclaw_base_url,
        openclaw_api_key=_optional("OPENCLAW_API_KEY"),
        parent_agent_id=_required("PARENT_AGENT_ID"),
        caregiver_agent_id=_required("CAREGIVER_AGENT_ID"),
        openclaw_timeout_s=int(_optional("OPENCLAW_TIMEOUT_S", "30")),
        openclaw_mock=openclaw_mock,
    )
