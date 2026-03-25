import time

from config import load_settings
from openclaw_client import OpenClawClient
from router import route_message
from telegram_client import TelegramClient


def main() -> None:
    settings = load_settings()
    telegram = TelegramClient(settings)
    openclaw = OpenClawClient(settings)

    print("OpenClaw Care Companion bot starting...")

    last_update_id: int | None = None
    existing = telegram.get_updates()
    if existing.get("result"):
        last_update_id = existing["result"][-1]["update_id"] + 1
        print(f"Skipped {len(existing['result'])} old message(s).")

    print("Listening for Telegram messages...\n")

    while True:
        try:
            updates = telegram.get_updates(offset=last_update_id)
            for update in updates.get("result", []):
                last_update_id = update["update_id"] + 1
                message = update.get("message", {})
                text = message.get("text", "").strip()
                chat_id = str(message.get("chat", {}).get("id", ""))

                if not text or not chat_id:
                    continue

                route = route_message(settings, chat_id)
                if route.deny_reason:
                    continue

                try:
                    reply = openclaw.query_agent(route.agent_id, text)
                except Exception as exc:
                    reply = f"Sorry, I hit an error: {exc}"

                telegram.send_message(chat_id, reply)

        except Exception as exc:
            print(f"Polling error: {exc}")
            time.sleep(5)


if __name__ == "__main__":
    main()
