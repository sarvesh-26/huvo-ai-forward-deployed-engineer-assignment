from copy import deepcopy
DEFAULT_MEMORY = {
    "budget": None, "budget_currency": "INR", "configuration": None,
    "interest_level": "unknown", "location_preference": None,
    "purchase_timeline": None, "purpose": None, "site_visit_status": "not_requested",
    "site_visit_date": None, "site_visit_time": None, "follow_up_required": False,
    "follow_up_at": None, "communication_status": "active", "human_escalation": False,
    "lead_stage": "new", "objections": [], "missing_information": [],
    "conversation_ended": False, "summary": ""
}
class SessionStore:
    def __init__(self): self._sessions = {}
    def get_or_create(self, sid):
        if sid not in self._sessions: self._sessions[sid] = {"messages": [], "memory": deepcopy(DEFAULT_MEMORY)}
        return self._sessions[sid]
    def append_message(self, sid, role, content): self.get_or_create(sid)["messages"].append({"role": role, "content": content})
    def update_memory(self, sid, updates):
        mem = self.get_or_create(sid)["memory"]
        for k,v in updates.items():
            if v is not None and k in mem: mem[k] = v
    def get_messages(self, sid): return self.get_or_create(sid)["messages"]
    def get_memory(self, sid): return deepcopy(self.get_or_create(sid)["memory"])
    def reset(self, sid): self._sessions.pop(sid, None)
store = SessionStore()
