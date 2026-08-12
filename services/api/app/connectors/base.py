from abc import ABC,abstractmethod
from dataclasses import dataclass
from enum import StrEnum

class Capability(StrEnum):
    DISCOVER="discover"; READ_ANALYTICS="read_analytics"; CREATE_DRAFT="create_draft"; PUBLISH="publish"; OAUTH="oauth"
@dataclass(frozen=True)
class ConnectorInfo:
    platform:str; adapter:str; capabilities:frozenset[Capability]; configured:bool=False
class PlatformConnector(ABC):
    info:ConnectorInfo
    @abstractmethod
    async def discover(self,query:str)->list[dict]: ...
    @abstractmethod
    async def create_draft(self,payload:dict)->dict: ...
    @abstractmethod
    async def publish(self,payload:dict)->dict: ...

