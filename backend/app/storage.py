from __future__ import annotations
import hashlib, json, sqlite3
from pathlib import Path
from typing import Any

SCHEMA = '''
CREATE TABLE IF NOT EXISTS projects (project_id TEXT PRIMARY KEY, revision TEXT NOT NULL, payload_json TEXT NOT NULL, created_at TEXT NOT NULL, updated_at TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS field_meta (project_id TEXT NOT NULL, field_key TEXT NOT NULL, value_json TEXT NOT NULL, source_type TEXT NOT NULL, state TEXT NOT NULL, source_ref TEXT NOT NULL, updated_by TEXT NOT NULL, updated_at TEXT NOT NULL, PRIMARY KEY(project_id, field_key));
CREATE TABLE IF NOT EXISTS audit_log (id INTEGER PRIMARY KEY AUTOINCREMENT, project_id TEXT NOT NULL, who TEXT NOT NULL, event_when TEXT NOT NULL, what TEXT NOT NULL, why TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS originals (file_id TEXT PRIMARY KEY, project_id TEXT NOT NULL, filename TEXT NOT NULL, sha256 TEXT NOT NULL, stored_path TEXT NOT NULL, uploaded_at TEXT NOT NULL);
'''

class ProjectStore:
    def __init__(self, db_path: str | Path, originals_dir: str | Path):
        self.db_path=Path(db_path); self.originals_dir=Path(originals_dir); self.originals_dir.mkdir(parents=True,exist_ok=True)
        with self._connect() as db: db.executescript(SCHEMA)
    def _connect(self):
        db=sqlite3.connect(self.db_path); db.row_factory=sqlite3.Row; return db
    def save_project(self, project: dict[str,Any], who: str, why: str, when: str):
        with self._connect() as db:
            db.execute('INSERT INTO projects VALUES (?,?,?,?,?) ON CONFLICT(project_id) DO UPDATE SET revision=excluded.revision,payload_json=excluded.payload_json,updated_at=excluded.updated_at',(project['project_id'],project['revision'],json.dumps(project,ensure_ascii=False),when,when))
            for key,meta in project.get('field_meta',{}).items():
                db.execute('INSERT OR REPLACE INTO field_meta VALUES (?,?,?,?,?,?,?,?)',(project['project_id'],key,json.dumps(meta.get('value')),meta['source_type'],meta['state'],meta.get('source_ref',''),meta['updated_by'],meta['updated_at']))
            db.execute('INSERT INTO audit_log(project_id,who,event_when,what,why) VALUES (?,?,?,?,?)',(project['project_id'],who,when,'PROJECT_SAVED',why))
    def append_audit(self, project_id: str, who: str, when: str, what: str, why: str):
        with self._connect() as db: db.execute('INSERT INTO audit_log(project_id,who,event_when,what,why) VALUES (?,?,?,?,?)',(project_id,who,when,what,why))
    def store_original(self, project_id: str, file_id: str, filename: str, content: bytes, uploaded_at: str) -> str:
        digest=hashlib.sha256(content).hexdigest(); path=self.originals_dir / f'{digest}-{filename}'; path.write_bytes(content)
        with self._connect() as db: db.execute('INSERT INTO originals VALUES (?,?,?,?,?,?)',(file_id,project_id,filename,digest,str(path),uploaded_at))
        return digest
    def audit_entries(self, project_id: str):
        with self._connect() as db: return [dict(r) for r in db.execute('SELECT * FROM audit_log WHERE project_id=? ORDER BY id',(project_id,))]
