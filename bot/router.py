from dataclasses import dataclass

from config import Settings


@dataclass(frozen=True)
class RouteResult:
    agent_id: str | None
    agent_label: str | None
    deny_reason: str | None


def route_message(settings: Settings, chat_id: str) -> RouteResult:
    if chat_id == settings.parent_chat_id:
        return RouteResult(agent_id=settings.parent_agent_id, agent_label="parent", deny_reason=None)
    if chat_id == settings.caregiver_chat_id:
        return RouteResult(agent_id=settings.caregiver_agent_id, agent_label="caregiver", deny_reason=None)
    return RouteResult(agent_id=None, agent_label=None, deny_reason="unauthorized")
