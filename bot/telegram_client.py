import requests

from config import Settings


class TelegramClient:
    def __init__(self, settings: Settings) -> None:
        self._settings = settings
        self._base_url = f"https://api.telegram.org/bot{settings.telegram_bot_token}"

    def send_message(self, chat_id: str, text: str) -> None:
        url = f"{self._base_url}/sendMessage"
        for chunk in _chunk(text, 4000):
            resp = requests.post(url, json={"chat_id": chat_id, "text": chunk}, timeout=30)
            resp.raise_for_status()

    def get_updates(self, offset: int | None = None) -> dict:
        url = f"{self._base_url}/getUpdates"
        params: dict[str, int] = {"timeout": 30}
        if offset is not None:
            params["offset"] = offset
        resp = requests.get(url, params=params, timeout=30)
        resp.raise_for_status()
        return resp.json()


def _chunk(text: str, size: int) -> list[str]:
    return [text[i : i + size] for i in range(0, len(text), size)]
