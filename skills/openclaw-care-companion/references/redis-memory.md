# Redis Memory

Use Redis to store parent profile, medication list, schedule, and check-in history. Prefer the OpenClaw Redis memory plugin when available; use the custom schema fallback if not.

## Option A: OpenClaw Redis Memory Plugin (preferred)
Use `openclaw-redis-agent-memory` with these tools:
- `memory_recall` to fetch parent profile/schedule/meds
- `memory_store` to persist check-ins and updates
- `memory_forget` to remove outdated or incorrect info

**Recommended namespace pattern**
- `namespace`: `care-companion`
- `userId`: `caregiver:<caregiver_id>:parent:<parent_id>`

**Store examples**
- Parent profile: name, timezone, emergency contact
- Schedule: preferred check-in time + timezone
- Medication list: name, dose, timing
- Check-in events: date, adherence status, free-text note

## Option B: Custom Redis Schema (fallback)
Use these keys if the plugin is unavailable:

- `oc:care:<caregiver_id>:parent:<parent_id>:profile` (HASH)
  - `name`, `timezone`, `emergency_contact_name`, `emergency_contact_relationship`

- `oc:care:<caregiver_id>:parent:<parent_id>:schedule` (HASH)
  - `checkin_time`, `timezone`

- `oc:care:<caregiver_id>:parent:<parent_id>:meds` (STRING JSON or LIST)
  - JSON example: `[{"name":"Metformin","dose":"500mg","timing":"morning"}]`

- `oc:care:<caregiver_id>:parent:<parent_id>:checkins` (STREAM)
  - Fields: `date`, `status` (`taken`|`missed`|`unknown`), `notes`

**Retrieval pattern**
- Read `profile`, `schedule`, and `meds` before any proactive outreach.
- Append a `checkins` stream entry for each response.
