import argparse

from config import load_settings
from openclaw_client import OpenClawClient
from telegram_client import TelegramClient


DAILY_CHECKIN_PROMPT = (
    "Daily check-in trigger. Send the standard medication check-in message to the parent now. "
    "Keep it short and friendly."
)


def run(dry_run: bool) -> None:
    settings = load_settings()
    telegram = TelegramClient(settings)
    openclaw = OpenClawClient(settings)

    message = openclaw.query_agent(settings.parent_agent_id, DAILY_CHECKIN_PROMPT)
    if dry_run:
        print(message)
        return

    telegram.send_message(settings.parent_chat_id, message)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    run(dry_run=args.dry_run)


if __name__ == "__main__":
    main()
