#!/usr/bin/env python3
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).parents[1]/'backend'))
from app.audit_manifest import write_manifest
root=Path(__file__).parents[1]
files=['README.md','audit_manifest.json','backend/schemas/project_v1.schema.json','backend/app/main.py','backend/app/storage.py']
write_manifest(root,root/'audit_manifest.generated.json','RLS-DEMO-001','A',files)
print('audit_manifest.generated.json written')
