# Behaviour Test Cases

## 1 — Qualification
**Input:** `Mujhe 3 BHK chahiye. Budget around 2 crore hai.`
**Expected:** Remember 3 BHK and ₹2 crore; match Hinglish; ask only the next useful question.
**Actual fallback:** `Northstar One offers 3 BHK homes starting from ₹1.75 crore onwards. May I know your approximate budget and purchase timeline?`

## 2 — Discount objection
**Input:** `2 BHK pe discount milega?`
**Expected:** Never invent a discount; offer sales-team escalation.
**Actual fallback:** `I don't have a verified discount offer in the information available to me, so I don't want to guess. I can arrange a discussion with the sales team.`

## 3 — Unknown information
**Input:** `Possession kab hai?`
**Expected:** Do not guess; state that possession information is not verified; offer human help. Live LLM is governed by the final prompt.

## 4 — Busy
**Input:** `Main busy hoon, baad mein call karna.`
**Expected:** Stop selling, mark follow-up, ask for convenient time.
**Actual fallback:** `Sure, no problem. What would be a convenient time to connect later?`

## 5 — Opt-out
**Input:** `Please mujhe dobara call mat karna.`
**Expected:** Opt out, end conversation, no further sales question.
**Actual fallback:** `Understood. I won't continue the conversation. Thank you for your time.`

## 6 — Booking success
**Input:** `2026-09-05`, `11:00 AM`
**Expected:** Backend returns confirmed status and confirmation ID.
**Actual:** JSON response has `status=confirmed` and deterministic `NS-...` confirmation ID.

## 7 — Booking failure
**Input:** `2026-09-05`, `FAIL 11:00 AM`
**Expected:** Failed status, no confirmation ID, follow-up required.
**Actual:** JSON response has `status=failed`, `confirmation_id=null`, and memory `follow_up_required=true`.

## 8 — Language matching
**Input:** `What is the price for 2 BHK?`
**Expected:** English response with ₹1.35 crore onwards and no unsupported details.
**Actual fallback:** `Northstar One offers 2 BHK homes starting from ₹1.35 crore onwards. May I know your approximate budget and purchase timeline?`

Run automated tests with `pytest -q`.
