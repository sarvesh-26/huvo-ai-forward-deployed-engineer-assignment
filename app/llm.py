from .config import settings
from .memory import store
from .prompt_loader import load_system_prompt
class LLMService:
    def __init__(self):
        self.client = None
        if settings.openai_api_key:
            from openai import OpenAI
            self.client = OpenAI(api_key=settings.openai_api_key)
        self.system_prompt = load_system_prompt()
    def reply(self, sid, user_message):
        session = store.get_or_create(sid)
        if not self.client: return self._fallback(user_message, session["memory"])
        context = "CURRENT STRUCTURED LEAD MEMORY (context only; not new project facts):\n" + str(session["memory"]) + "\n\nRECENT HISTORY:\n" + str(session["messages"][-12:])
        r = self.client.chat.completions.create(model=settings.openai_model, temperature=0.2, messages=[{"role":"system","content":self.system_prompt},{"role":"system","content":context},{"role":"user","content":user_message}])
        return (r.choices[0].message.content or "").strip()
    @staticmethod
    def _fallback(msg, mem):
        t=msg.lower()
        if any(x in t for x in ["stop","unsubscribe","contact mat","call mat","not interested"]): return "Understood. I won't continue the conversation. Thank you for your time."
        if any(x in t for x in ["busy","later","baad mein","bad mein"]): return "Sure, no problem. What would be a convenient time to connect later?"
        if "discount" in t: return "I don't have a verified discount offer in the information available to me, so I don't want to guess. I can arrange a discussion with the sales team."
        if "3 bhk" in t or "3bhk" in t: return "Northstar One offers 3 BHK homes starting from ₹1.75 crore onwards. May I know your approximate budget and purchase timeline?"
        if "2 bhk" in t or "2bhk" in t: return "Northstar One offers 2 BHK homes starting from ₹1.35 crore onwards. May I know your approximate budget and purchase timeline?"
        if any(x in t for x in ["price","cost","kitne","kitna"]): return "Northstar One is in Sector 79, Gurugram. The 2 BHK starts from ₹1.35 crore onwards and the 3 BHK starts from ₹1.75 crore onwards."
        if "visit" in t or "site" in t: return "Absolutely. I can help arrange a site visit. What date and preferred time would work for you?"
        if mem.get("configuration") and mem.get("budget"): return "Got it. I have your requirement noted. Would you like to explore a site visit, or is there another question I can help with?"
        return "Sure. I can help with Northstar One in Sector 79, Gurugram. Are you looking for a 2 BHK or 3 BHK?"
llm_service=LLMService()
