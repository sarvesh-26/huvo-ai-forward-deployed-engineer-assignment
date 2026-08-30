# Northstar Homes — AI Sales Agent

FastAPI-based conversational real-estate sales bot for the Huvo AI Forward Deployed Engineer assignment.

## Included
- Mandatory **FastAPI (Python)** backend
- Simple responsive web chat UI
- Final system prompt for both chat and voice
- English, Hindi and Hinglish language matching
- Session conversation memory and lead qualification
- Objection, busy, uninterested, opt-out and unknown-question handling
- Human escalation behaviour
- Simulated site-visit booking, including deterministic failure handling
- Post-conversation lead analytics
- Automated tests and documented test cases
- `.env.example` with no secrets

## Ground truth
Northstar Homes / Project Northstar One / Sector 79, Gurugram / 2 BHK and 3 BHK / 2 BHK ₹1.35 crore onwards / 3 BHK ₹1.75 crore onwards.

The agent is explicitly instructed not to invent discounts, inventory, availability, floor plans, amenities, possession dates, payment plans or any other unspecified fact.

## Run

Requires Python 3.10+.

```bash
python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000`.

Set `OPENAI_API_KEY` in `.env` for live LLM responses. If it is empty, a deterministic fallback responder keeps the app runnable for UI/flow demos. Default model: `gpt-4o-mini`.

## API
- `POST /api/chat` — send a customer message
- `POST /api/book-site-visit` — simulate booking
- `GET /api/analytics/{session_id}` — generate analytics
- `POST /api/reset/{session_id}` — reset a conversation
- `GET /health` — health check

To intentionally test booking failure, put `FAIL` in the date or time. A failed booking never gets a confirmation ID.

## Prompt approach
`prompt/system_prompt.md` is the final prompt. It defines: role/objective, ground-truth facts, anti-hallucination rules, language matching, progressive qualification, objections, busy/opt-out handling, unknown questions, human escalation, booking/tool truth, voice constraints and clean conversation endings.

The prompt makes the backend/tool result authoritative: the model cannot claim a site visit is confirmed unless the booking result is confirmed.

## Analytics
Fields include budget, currency, configuration, interest level, location preference, purchase timeline, purpose, site-visit status/date/time, follow-up requirement/time, communication status, human escalation, lead stage, objections, missing information, conversation-ended flag and summary.

## Tests
```bash
pytest -q
```
See `tests/test_cases.md` for input, expected behaviour and actual/fallback output examples.

## Assumptions / limitations
1. Only facts in the assignment are treated as verified project facts.
2. Site visits are simulated; there is no real calendar or CRM integration.
3. Conversation memory is in-memory and resets on process restart.
4. No speech-to-text/text-to-speech integration is included; the prompt is written to be voice-safe.
5. Production would use persistent storage, authentication, a real CRM/calendar, and a real escalation tool.

## AI tools used
OpenAI API via the official Python SDK when an API key is configured. No credentials are committed.

## Demo flow
Show: 3 BHK qualification → budget/timeline memory → discount objection → unknown possession question → successful site visit → failed site visit → analytics → prompt structure.

## Submission email
`submission_email_template.md` contains a ready-to-edit email template for the requested recipients.
