from dataclasses import dataclass
from typing import Awaitable,Callable
@dataclass(frozen=True)
class Tool:
    name:str; description:str; mutating:bool; requires_approval:bool; handler:Callable[...,Awaitable[dict]]
class ToolRegistry:
    def __init__(self): self._tools:dict[str,Tool]={}
    def register(self,tool:Tool):
        if tool.name in self._tools: raise ValueError(f"duplicate tool: {tool.name}")
        self._tools[tool.name]=tool
    def manifest(self): return [{"name":t.name,"description":t.description,"mutating":t.mutating,"requires_approval":t.requires_approval} for t in self._tools.values()]
    async def execute(self,name:str,args:dict,approved:bool=False):
        tool=self._tools.get(name)
        if not tool: raise KeyError(name)
        if tool.requires_approval and not approved: raise PermissionError("explicit approval required")
        return await tool.handler(**args)

