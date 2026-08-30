def build_analytics(memory, messages):
    a = dict(memory); users = [m for m in messages if m["role"] == "user"]
    a["message_count"] = len(messages); a["user_message_count"] = len(users)
    if a.get("conversation_ended"): a["lead_stage"] = a.get("lead_stage") or "closed"
    elif a.get("site_visit_status") == "confirmed": a["lead_stage"] = "site_visit_booked"
    elif a.get("interest_level") == "high": a["lead_stage"] = "qualified"
    elif users: a["lead_stage"] = a.get("lead_stage") or "engaged"
    if not a.get("summary"):
        a["summary"] = f"Lead discussed Northstar One; {a.get('configuration') or 'configuration not specified'}; {a.get('budget') or 'budget not specified'}; interest={a.get('interest_level')}; site_visit={a.get('site_visit_status')}."
    return a
