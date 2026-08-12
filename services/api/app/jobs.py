import json,uuid
from .database import Database
class JobQueue:
    def __init__(self,db:Database): self.db=db
    def enqueue(self,kind:str,payload:dict)->str:
        job_id=str(uuid.uuid4())
        with self.db.connect() as c:c.execute("INSERT INTO jobs(id,kind,status,payload_json) VALUES(?,?,'QUEUED',?)",(job_id,kind,json.dumps(payload)))
        self.db.audit('system','job.enqueued','job',job_id,{'kind':kind})
        return job_id

