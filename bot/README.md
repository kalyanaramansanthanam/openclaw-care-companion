# OpenClaw Care Companion Bot

## What this is
A single Telegram bot that routes messages to two OpenClaw agents:
- Parent agent for daily medication check-ins
- Caregiver agent for onboarding and summaries

## Files
- `app.py` runs the Telegram long-polling bot
- `scheduler.py` sends the daily check-in (use cron)
- `openclaw_client.py` is the OpenClaw API adapter
- `router.py` selects the agent by `chat_id`
- `config.example.env` lists required environment variables

## Setup
1. Create a Telegram bot and copy the token.
2. Set the caregiver and parent chat IDs.
3. Configure your OpenClaw runtime and agent IDs.
4. Install dependencies.

## Environment Variables
Copy `config.example.env` to `.env` and fill in the values:
- `TELEGRAM_BOT_TOKEN`
- `CAREGIVER_CHAT_ID`
- `PARENT_CHAT_ID`
- `OPENCLAW_BASE_URL`
- `OPENCLAW_API_KEY` (optional)
- `PARENT_AGENT_ID`
- `CAREGIVER_AGENT_ID`
- `OPENCLAW_TIMEOUT_S` (optional)
- `OPENCLAW_MOCK` to bypass OpenClaw for local testing

## Run the bot
```bash
cd /home/coder/hackathon-project/bot
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python3 app.py
```

## Run a daily check-in (manual)
```bash
python3 scheduler.py --dry-run
python3 scheduler.py
```

## Cron example
Run daily at 9:00 AM server time:
```bash
0 9 * * * /usr/bin/python3 /home/coder/hackathon-project/bot/scheduler.py >> /home/coder/hackathon-project/bot/cron.log 2>&1
```

## OpenClaw API Notes
This bot expects an OpenClaw HTTP endpoint that accepts:
- `POST /agents/{agent_id}/query`
- Body: `{ "messages": [{"role": "user", "content": "..."}] }`
- Response: `{ "message": { "content": "..." } }`

If your OpenClaw API differs, update `openclaw_client.py`.
