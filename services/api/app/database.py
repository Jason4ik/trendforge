import json, sqlite3
from contextlib import contextmanager
from pathlib import Path

SCHEMA="""
CREATE TABLE IF NOT EXISTS audit_log(id INTEGER PRIMARY KEY, occurred_at TEXT DEFAULT CURRENT_TIMESTAMP, actor TEXT NOT NULL, action TEXT NOT NULL, resource_type TEXT NOT NULL, resource_id TEXT, details_json TEXT NOT NULL DEFAULT '{}');
CREATE TABLE IF NOT EXISTS jobs(id TEXT PRIMARY KEY, kind TEXT NOT NULL, status TEXT NOT NULL CHECK(status IN ('QUEUED','RUNNING','SUCCEEDED','FAILED','CANCELLED')), payload_json TEXT NOT NULL, attempts INTEGER NOT NULL DEFAULT 0, created_at TEXT DEFAULT CURRENT_TIMESTAMP, updated_at TEXT DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS opportunities(id TEXT PRIMARY KEY, title TEXT NOT NULL, platform TEXT NOT NULL, velocity REAL NOT NULL, fit REAL NOT NULL, competition REAL NOT NULL, rights TEXT NOT NULL, score REAL NOT NULL, created_at TEXT DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS creators(id TEXT PRIMARY KEY, platform TEXT NOT NULL, handle TEXT NOT NULL, display_name TEXT NOT NULL, followers INTEGER DEFAULT 0, engagement_rate REAL DEFAULT 0, relevance REAL DEFAULT 0, growth_velocity REAL DEFAULT 0, relationship_status TEXT DEFAULT 'UNTRACKED');
CREATE TABLE IF NOT EXISTS media_assets(id TEXT PRIMARY KEY, source_url TEXT NOT NULL, rights TEXT NOT NULL, owner TEXT, license_uri TEXT, permission_evidence TEXT, sha256 TEXT, created_at TEXT DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS content_items(id TEXT PRIMARY KEY, title TEXT NOT NULL, state TEXT NOT NULL, platform_targets_json TEXT NOT NULL, source_asset_ids_json TEXT NOT NULL, original_angle TEXT NOT NULL, approved_by TEXT, approved_at TEXT, created_at TEXT DEFAULT CURRENT_TIMESTAMP, updated_at TEXT DEFAULT CURRENT_TIMESTAMP);
"""
class Database:
    def __init__(self,path:Path): self.path=path
    @contextmanager
    def connect(self):
        self.path.parent.mkdir(parents=True,exist_ok=True)
        conn=sqlite3.connect(self.path)
        conn.row_factory=sqlite3.Row
        conn.execute("PRAGMA journal_mode=WAL")
        conn.execute("PRAGMA foreign_keys=ON")
        conn.execute("PRAGMA busy_timeout=5000")
        try: yield conn; conn.commit()
        finally: conn.close()
    def initialize(self):
        with self.connect() as c: c.executescript(SCHEMA)
    def audit(self,actor,action,resource_type,resource_id=None,details=None):
        with self.connect() as c:c.execute("INSERT INTO audit_log(actor,action,resource_type,resource_id,details_json) VALUES(?,?,?,?,?)",(actor,action,resource_type,resource_id,json.dumps(details or {},sort_keys=True)))

