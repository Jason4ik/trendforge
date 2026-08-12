from .base import Capability,ConnectorInfo,PlatformConnector
class MockConnector(PlatformConnector):
    def __init__(self,platform:str): self.info=ConnectorInfo(platform,"mock",frozenset({Capability.DISCOVER,Capability.CREATE_DRAFT,Capability.READ_ANALYTICS,Capability.PUBLISH}))
    async def discover(self,query:str): return [{"platform":self.info.platform,"title":f"Demo signal for {query}","source":"mock"}]
    async def create_draft(self,payload:dict): return {"status":"DRAFT","platform":self.info.platform,"payload":payload}
    async def publish(self,payload:dict): return {"status":"MOCK_PUBLISHED","platform":self.info.platform,"external_id":"mock-only"}
def registry(): return {p:MockConnector(p) for p in ('youtube','meta','tiktok','x')}

