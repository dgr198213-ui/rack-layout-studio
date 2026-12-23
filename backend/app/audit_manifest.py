from __future__ import annotations
import hashlib, json
from pathlib import Path
from typing import Iterable

def build_manifest(root: str|Path, project_id: str, revision: str, files: Iterable[str]) -> dict:
    root=Path(root); entries=[]
    for name in sorted(files):
        path=root/name
        if not path.is_file(): continue
        entries.append({'path':name,'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'size_bytes':path.stat().st_size})
    return {'project_id':project_id,'revision':revision,'manifest_version':'1','files':entries,'validation_status':'DOCUMENTADO_NO_VALIDADO'}

def write_manifest(root: str|Path, output: str|Path, project_id: str, revision: str, files: Iterable[str]):
    Path(output).write_text(json.dumps(build_manifest(root,project_id,revision,files),ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
