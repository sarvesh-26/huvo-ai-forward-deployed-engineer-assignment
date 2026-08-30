import hashlib
from datetime import datetime

def book_site_visit(date: str, time: str) -> dict:
    if "fail" in date.lower() or "fail" in time.lower():
        return {"status":"failed","message":"The site-visit booking service could not confirm that slot. Please try another date or time, or I can connect you with a human sales representative.","confirmation_id":None}
    try: datetime.strptime(date, "%Y-%m-%d")
    except ValueError: return {"status":"failed","message":"I couldn't validate that date. Please provide the date in YYYY-MM-DD format.","confirmation_id":None}
    token = hashlib.sha256(f"{date}|{time}".encode()).hexdigest()[:10].upper()
    return {"status":"confirmed","message":f"Your site visit is confirmed for {date} at {time}.","confirmation_id":f"NS-{token}"}
