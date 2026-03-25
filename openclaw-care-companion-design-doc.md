# OpenClaw Care Companion — Two-Agent, Single-Bot Design

## Summary
Deploy one Telegram bot service that hosts two OpenClaw agent configs. The parent-facing agent is health-only and uses the `openclaw-care-companion` skill. The caregiver-facing agent handles onboarding and summaries. A simple router chooses the agent by sender `chat_id`. Redis stores parent profile, meds, schedule, and adherence history. A cron job triggers daily check-ins.

## Goals
- Daily medication check-ins at caregiver-defined time/timezone
- Minimal caregiver onboarding
- Persistent Redis memory for parent profile, meds, schedule, and adherence
- Strict health-only scope enforcement for the parent

## Non-Goals
- Medical diagnosis/treatment advice
- General personal assistant tasks
- Automatic escalation on missed doses (log only)

## Users & Roles
- **Caregiver (kid):** onboarding + summaries
- **Parent (receiver):** daily check-ins

## Architecture
**Components**
- Telegram Bot Service (single deployment)
- OpenClaw Agent (parent, health-only)
- OpenClaw Agent (caregiver, admin)
- Redis memory (plugin or custom schema)
- Cron scheduler (daily trigger)

**Router logic (inside the bot)**
- If `chat_id == parent_id` → Parent Agent
- If `chat_id == caregiver_id` → Caregiver Agent
- Else → unauthorized/ignore

## Core Flows

### Caregiver Onboarding
Collect and store:
- Parent name
- Preferred daily check-in time + timezone
- Medication list (name, dose, timing)
- Emergency contact (name + relationship)

### Daily Check-in
1. Cron triggers at scheduled time.
2. Parent agent sends brief check-in message.
3. Parent responds.
4. Response is logged in Redis.
5. Missed dose/no response → log only (no escalation).

### Parent Replies
- Confirm and log adherence.
- If unclear, ask one brief clarification question.
- Refuse unrelated requests; redirect to health check.

### Caregiver Updates
- Provide brief adherence summary on request.

## Scope Guardrails
- Parent agent is **health-only**.
- Parent agent has **no tool access** beyond messaging + memory.
- Parent agent refuses non-health requests and does not disclose caregiver info.

## Skill Contents (openclaw-care-companion)
The skill is the instruction set the parent agent follows. It includes:
- **SKILL.md**: Health-only workflow, onboarding steps, daily check-in behavior, refusal rules.
- **Message templates**: Short, friendly prompts for check-ins and refusals.
- **Memory rules**: What to store/recall (profile, meds, schedule, check-ins) and how to log responses.
- **Tool constraints**: Explicitly limits actions to messaging + memory tools only.

## Memory & Data
**Preferred:** `openclaw-redis-agent-memory` plugin (memory tools)

**Fallback Redis schema**
- `oc:care:<caregiver_id>:parent:<parent_id>:profile` (HASH)
- `oc:care:<caregiver_id>:parent:<parent_id>:schedule` (HASH)
- `oc:care:<caregiver_id>:parent:<parent_id>:meds` (JSON or LIST)
- `oc:care:<caregiver_id>:parent:<parent_id>:checkins` (STREAM)

## Scheduler
- Cron runs daily and triggers the parent agent using the stored schedule/timezone.

## Failure Modes
- Parent doesn’t respond → log only
- Redis unavailable → respond with error + retry later
- Telegram send fails → retry + log failure

## Privacy & Safety
- Collect only health-related info.
- Do not expose caregiver details to parent.
- Direct medical advice to professionals.

## Deployment Summary
- Deploy **one Telegram bot**
- Load **two agent configs** in the bot
- Configure Redis
- Add cron job for daily trigger
