import os
from pathlib import Path
os.environ['TRENDFORGE_DATA_DIR']='/tmp/trendforge-test'
from app.scoring import opportunity_score
from app.security import require_local_request
from app.tools import Tool,ToolRegistry
import asyncio
import pytest

def test_score_rewards_fit_and_penalizes_competition():
    assert opportunity_score(80,90,20)>opportunity_score(80,60,80)
def test_score_rejects_invalid_input():
    with pytest.raises(ValueError): opportunity_score(101,50,50)
def test_local_request_boundary():
    require_local_request('127.0.0.1:8765')
    with pytest.raises(PermissionError): require_local_request('example.com')
def test_approval_gate():
    async def handler(): return {'ok':True}
    async def exercise():
        r=ToolRegistry();r.register(Tool('publish','publish',True,True,handler))
        with pytest.raises(PermissionError): await r.execute('publish',{})
        assert await r.execute('publish',{},approved=True)=={'ok':True}
    asyncio.run(exercise())
