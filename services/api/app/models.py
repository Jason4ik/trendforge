from enum import StrEnum
from pydantic import BaseModel, Field

class RightsState(StrEnum):
    OWNED="OWNED"
    COMMERCIAL_USE_ALLOWED="COMMERCIAL_USE_ALLOWED"
    PERMISSION_REQUIRED="PERMISSION_REQUIRED"
    REFERENCE_ONLY="REFERENCE_ONLY"

class WorkflowState(StrEnum):
    IDEA="IDEA"
    RESEARCH="RESEARCH"
    DRAFTING="DRAFTING"
    APPROVAL="APPROVAL"
    SCHEDULED="SCHEDULED"
    PUBLISHED="PUBLISHED"
    ARCHIVED="ARCHIVED"

class MediaAsset(BaseModel):
    id:str
    source_url:str
    rights:RightsState
    owner:str|None=None
    license_uri:str|None=None
    permission_evidence:str|None=None
    sha256:str|None=None

class Opportunity(BaseModel):
    id:str
    title:str
    platform:str
    velocity:float=Field(ge=0,le=100)
    fit:float=Field(ge=0,le=100)
    competition:float=Field(ge=0,le=100)
    rights:RightsState=RightsState.REFERENCE_ONLY
    score:float=Field(ge=0,le=100)

class Creator(BaseModel):
    id:str
    platform:str
    handle:str
    display_name:str
    followers:int=0
    engagement_rate:float=0
    relevance:float=0
    growth_velocity:float=0
    relationship_status:str="UNTRACKED"

class ContentItem(BaseModel):
    id:str
    title:str
    state:WorkflowState=WorkflowState.IDEA
    platform_targets:list[str]=Field(default_factory=list)
    source_asset_ids:list[str]=Field(default_factory=list)
    original_angle:str
    approved_by:str|None=None

class PublishRequest(BaseModel):
    content_id:str
    platform:str
    explicit_approval:bool=False
