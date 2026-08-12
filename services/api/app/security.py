import hmac, os
from dataclasses import dataclass
try: import keyring
except ImportError: keyring=None

SERVICE="com.trendforge.desktop"
@dataclass
class SecretStore:
    service:str=SERVICE
    def set(self,account:str,value:str):
        if not keyring: raise RuntimeError("Install keyring to use macOS Keychain")
        keyring.set_password(self.service,account,value)
    def get(self,account:str)->str|None:
        if not keyring: return None
        return keyring.get_password(self.service,account)

def require_local_request(host:str|None):
    if host and host.split(':')[0] not in {'127.0.0.1','localhost','testserver'}: raise PermissionError("local requests only")

def verify_token(provided:str|None):
    expected=os.getenv('TRENDFORGE_LOCAL_TOKEN')
    return not expected or (provided is not None and hmac.compare_digest(provided,expected))

