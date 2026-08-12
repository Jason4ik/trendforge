import os
from pathlib import Path
from fastapi import FastAPI,Header,HTTPException,Request
from fastapi.middleware.cors import CORSMiddleware
from .connectors.mock import registry
from .database import Database
from .models import PublishRequest
from .scoring import opportunity_score
from .security import require_local_request,verify_token

DATA=Path(os.getenv('TRENDFORGE_DATA_DIR',Path.home()/'Library/Application Support/TrendForge'))
db=Database(DATA/'trendforge.db'); connectors=registry()
app=FastAPI(title='TrendForge Local API',version='0.1.0',docs_url=None,redoc_url=None)
app.add_middleware(CORSMiddleware,allow_origins=['http://localhost:1420','http://127.0.0.1:1420','tauri://localhost'],allow_credentials=False,allow_methods=['GET','POST'],allow_headers=['content-type','x-trendforge-token'])
@app.on_event('startup')
def startup():
    db.initialize()
    with db.connect() as c:
        if not c.execute('SELECT 1 FROM opportunities LIMIT 1').fetchone():
            rows=[('1','AI agents are becoming personal operating systems','YouTube',92,96,48,'REFERENCE_ONLY'),('2','Humanoid robots enter commercial warehouses','TikTok',87,89,54,'REFERENCE_ONLY'),('3','The creator economy moves to owned communities','Instagram',73,91,35,'COMMERCIAL_USE_ALLOWED')]
            c.executemany('INSERT INTO opportunities(id,title,platform,velocity,fit,competition,rights,score) VALUES(?,?,?,?,?,?,?,?)',[r+(opportunity_score(r[3],r[4],r[5]),) for r in rows])
@app.middleware('http')
async def local_only(request:Request,call_next):
    try: require_local_request(request.headers.get('host'))
    except PermissionError as e: raise HTTPException(403,str(e))
    return await call_next(request)
@app.get('/health')
def health(): return {'status':'ok','mode':'ASSIST','database':'sqlite-wal'}
@app.get('/api/opportunities')
def opportunities():
    with db.connect() as c:return [dict(r) for r in c.execute('SELECT id,title,platform,velocity,fit,competition,rights,score FROM opportunities ORDER BY score DESC')]
@app.get('/api/connectors')
def connector_list(): return [{**vars(c.info),'capabilities':sorted(c.info.capabilities)} for c in connectors.values()]
@app.post('/api/publish')
async def publish(body:PublishRequest,x_trendforge_token:str|None=Header(None)):
    if not verify_token(x_trendforge_token): raise HTTPException(401,'invalid local token')
    if not body.explicit_approval: raise HTTPException(409,'ASSIST mode requires explicit user approval')
    connector=connectors.get(body.platform.lower())
    if not connector: raise HTTPException(404,'connector unavailable')
    result=await connector.publish({'content_id':body.content_id})
    db.audit('local-user','publish.approved','content',body.content_id,{'platform':body.platform,'adapter':'mock'})
    return result

