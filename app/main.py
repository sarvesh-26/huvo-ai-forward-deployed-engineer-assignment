from pathlib import Path
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from .analytics import build_analytics
from .booking import book_site_visit
from .extractor import extract_memory
from .llm import llm_service
from .memory import store
from .models import *
app=FastAPI(title="Northstar Homes AI Sales Agent",version="1.0.0")
app.add_middleware(CORSMiddleware,allow_origins=["*"],allow_credentials=True,allow_methods=["*"],allow_headers=["*"])
STATIC=Path(__file__).resolve().parent.parent/"static"
app.mount("/static",StaticFiles(directory=STATIC),name="static")
@app.get("/")
def index(): return FileResponse(STATIC/"index.html")
@app.get("/health")
def health(): return {"status":"ok"}
@app.post("/api/chat",response_model=ChatResponse)
def chat(r:ChatRequest):
    s=store.get_or_create(r.session_id)
    if s["memory"]["conversation_ended"]: return ChatResponse(session_id=r.session_id,reply="The conversation has already ended. Please start a new chat if you'd like to continue.",memory=s["memory"])
    store.append_message(r.session_id,"user",r.message); store.update_memory(r.session_id,extract_memory(r.message)); reply=llm_service.reply(r.session_id,r.message); store.append_message(r.session_id,"assistant",reply)
    return ChatResponse(session_id=r.session_id,reply=reply,memory=store.get_memory(r.session_id))
@app.post("/api/book-site-visit",response_model=BookingResponse)
def book(r:BookingRequest):
    result=book_site_visit(r.date,r.time)
    if result["status"]=="confirmed": store.update_memory(r.session_id,{"site_visit_status":"confirmed","site_visit_date":r.date,"site_visit_time":r.time,"lead_stage":"site_visit_booked"})
    else: store.update_memory(r.session_id,{"site_visit_status":"failed","site_visit_date":r.date,"site_visit_time":r.time,"follow_up_required":True,"lead_stage":"booking_failed"})
    return BookingResponse(**result)
@app.get("/api/analytics/{session_id}",response_model=AnalyticsResponse)
def analytics(session_id:str):
    s=store.get_or_create(session_id); return AnalyticsResponse(session_id=session_id,analytics=build_analytics(s["memory"],s["messages"]))
@app.post("/api/reset/{session_id}")
def reset(session_id:str): store.reset(session_id); return {"status":"reset","session_id":session_id}
