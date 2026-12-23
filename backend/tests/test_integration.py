import json, tempfile
from pathlib import Path
from app.audit_manifest import build_manifest
from app.auth import ProjectRole, can, require
from app.catalog_importer import import_catalog
from app.exporters.bom_exporter import build_bom
from app.models import BaySpec
from app.storage import ProjectStore

def test_sqlite_project_members_audit_and_originals():
    with tempfile.TemporaryDirectory() as d:
        store=ProjectStore(Path(d)/'project.db',Path(d)/'originals')
        digest=store.store_original('P1','F1','catalog.csv',b'abc','now')
        store.add_member('P1','u1','DESIGNER','now'); store.append_audit('P1','u1','now','UPLOAD','catalog')
        assert len(digest)==64 and store.get_member_role('P1','u1')=='DESIGNER' and len(store.audit_entries('P1'))==1

def test_catalog_import_has_version_and_hash():
    items,digest=import_catalog(b'manufacturer_id,series_id,component_sku,component_type,width_mm,depth_mm,height_mm,max_load_kg\nM,S,SKU,BASTIDOR,2700,1100,9000,3000\n','catalog.csv','CAT-OFFICIAL','2026.1')
    assert len(items)==1 and len(digest)==64 and items[0].catalog_version=='2026.1'

def test_project_rbac():
    assert can(ProjectRole.DESIGNER,'edit') and not can(ProjectRole.VIEWER,'edit')
    try: require(ProjectRole.VIEWER,'release')
    except PermissionError: pass
    else: assert False

def test_audit_manifest_and_bom_export():
    with tempfile.TemporaryDirectory() as d:
        root=Path(d); (root/'project.json').write_text('{}')
        manifest=build_manifest(root,'P1','A',['project.json']); assert manifest['files'][0]['sha256']
    bay=BaySpec('V1','C1',0,0,2700,1100,4,1200,'M','S','SKU','2026.1')
    assert 'bay_id' in build_bom([bay]).splitlines()[0]
