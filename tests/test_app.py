from fastapi.testclient import TestClient
from app.main import app
from app.memory import store
client=TestClient(app)
def test_health(): assert client.get('/health').json()['status']=='ok'
def test_memory():
    s='memory';store.reset(s); d=client.post('/api/chat',json={'session_id':s,'message':'Mujhe 3 BHK chahiye, budget around 2 crore hai.'}).json(); assert d['memory']['configuration']=='3 BHK'; assert d['memory']['budget']=='₹2 crore'
def test_booking_success():
    s='success';store.reset(s); d=client.post('/api/book-site-visit',json={'session_id':s,'date':'2026-09-05','time':'11:00 AM'}).json(); assert d['status']=='confirmed'; assert d['confirmation_id'].startswith('NS-'); assert store.get_memory(s)['site_visit_status']=='confirmed'
def test_booking_failure():
    s='failure';store.reset(s); d=client.post('/api/book-site-visit',json={'session_id':s,'date':'2026-09-05','time':'FAIL 11:00 AM'}).json(); assert d['status']=='failed'; assert d['confirmation_id'] is None; assert store.get_memory(s)['follow_up_required'] is True
def test_optout():
    s='optout';store.reset(s); d=client.post('/api/chat',json={'session_id':s,'message':'Please mujhe dobara contact mat karna.'}).json(); assert d['memory']['communication_status']=='opted_out'; assert d['memory']['conversation_ended'] is True; d2=client.post('/api/chat',json={'session_id':s,'message':'What is the price?'}).json(); assert 'already ended' in d2['reply']
def test_analytics_fields():
    s='analytics';store.reset(s);client.post('/api/chat',json={'session_id':s,'message':'I want a 2 BHK for self use, budget 1.5 crore.'}); a=client.get(f'/api/analytics/{s}').json()['analytics']; assert all(k in a for k in ['budget','configuration','interest_level','site_visit_status','follow_up_required','lead_stage'])
