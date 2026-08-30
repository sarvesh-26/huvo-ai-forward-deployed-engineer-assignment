import re

def extract_memory(text: str) -> dict:
    lower = text.lower(); u = {}
    if re.search(r"\b3\s*bhk\b|\bthree\s*bhk\b", lower): u["configuration"] = "3 BHK"
    elif re.search(r"\b2\s*bhk\b|\btwo\s*bhk\b", lower): u["configuration"] = "2 BHK"
    crore = re.search(r"(\d+(?:\.\d+)?)\s*(?:crore|cr)\b", lower)
    lakh = re.search(r"(\d+(?:\.\d+)?)\s*(?:lakh|lac)\b", lower)
    if crore: u["budget"] = f"₹{crore.group(1)} crore"
    elif lakh: u["budget"] = f"₹{lakh.group(1)} lakh"
    if any(x in lower for x in ["immediately","right away","jaldi","abhi","this month"]): u["purchase_timeline"] = "immediate / near term"
    elif "3 months" in lower or "three months" in lower: u["purchase_timeline"] = "within 3 months"
    elif "6 months" in lower or "six months" in lower: u["purchase_timeline"] = "within 6 months"
    elif "next year" in lower: u["purchase_timeline"] = "next year"
    if any(x in lower for x in ["investment","invest","निवेश"]): u["purpose"] = "investment"
    elif any(x in lower for x in ["self use","khud reh","family ke liye"]): u["purpose"] = "self-use"
    if any(x in lower for x in ["not interested","no interest","interested nahi","interest nahi"]):
        u.update(interest_level="low", communication_status="inactive", conversation_ended=True, lead_stage="disqualified")
    elif "interested" in lower or "pasand" in lower: u["interest_level"] = "high"
    if any(x in lower for x in ["stop contacting","stop calling","don't contact","do not contact","remove me","unsubscribe","call mat karna","contact mat karna","message mat karna","mujhe contact mat karo"]):
        u.update(communication_status="opted_out", conversation_ended=True, lead_stage="opted_out")
    if any(x in lower for x in ["call later","contact later","busy","baad mein","bad mein","later call"]): u.update(follow_up_required=True, lead_stage="follow_up")
    if any(x in lower for x in ["human","agent se baat","sales person","salesperson","representative"]): u["human_escalation"] = True
    obs=[]
    if any(x in lower for x in ["too expensive","expensive","mehenga","budget se bahar"]): obs.append("price / budget")
    if "discount" in lower: obs.append("discount")
    if obs: u["objections"] = obs
    return u
