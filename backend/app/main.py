from dataclasses import asdict
from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.responses import Response
from pydantic import BaseModel
from app.models import BaySpec, CatalogItem, FieldMeta, RectObstacle
from app.engine.catalog_guard import check_manufacturer_isolation
from app.engine.collision_verifier import check_collisions_and_clearances
from app.engine.policy_gate import evaluate_policy_gate
from app.exporters.dxf_exporter import build_dxf
from app.exporters.bom_exporter import build_bom
from app.exporters.plaque_exporter import build_plaque

app=FastAPI(title="Rack Layout Studio API",version="0.1.0")
class ValidateRequest(BaseModel): mode:str="DRAFT_INTERNAL"

def sample():
    bays=[BaySpec("V1","C1",1200,3500,2700,1100,4,1200,"MFR-A","SER-1","SKU-A1","2026.1"),BaySpec("V2","C1",4400,3500,2700,1100,4,1200,"MFR-A","SER-1","SKU-A1","2026.1"),BaySpec("V3","C2",1200,8500,2700,1100,4,1200,"MFR-A","SER-1","SKU-A1","2026.1")]
    obstacles=[RectObstacle("P1","PILAR",18000,5000,800,800)]
    catalog=[CatalogItem("MFR-A","SER-1","SKU-A1","2026.1","CAT-A-2026","BASTIDOR",2700,1100,9000,3000)]
    fields={"load_unit.max_weight_kg":FieldMeta(1200,"fabricante","VERIFICADO","DOC-CARGA-01","ot","2026-12-23T00:00:00Z"),"floor_slab.capacity_kn_m2":FieldMeta(50,"validado_tecnico","VERIFICADO","SOLERA-01","ot","2026-12-23T00:00:00Z")}
    return bays,obstacles,catalog,fields

def run(mode):
    bays,obstacles,catalog,fields=sample(); issues=check_manufacturer_isolation(bays,catalog)+check_collisions_and_clearances(bays,obstacles,40000,20000,500,3200); gate=evaluate_policy_gate(mode,fields,issues)
    return bays,obstacles,issues,gate

@app.get("/api/health")
def health(): return {"status":"ok"}
@app.get("/api/project/example")
def example():
    bays,obs,issues,gate=run("DRAFT_INTERNAL"); return {"project_id":"RLS-DEMO-001","revision":"A","scope":"CONVENTIONAL_RACK_DESIGN_ONLY","scope_exclusions":["CERTIFIED_STRUCTURAL_CALCULATION","ELECTRONIC_SIGNATURE","SQLITE_PERSISTENCE","AUTOMATIC_NORMATIVE_EDITION_VERIFICATION"],"hall":{"width_mm":40000,"height_mm":20000},"bays":[asdict(x) for x in bays],"obstacles":[asdict(x) for x in obs],"issues":[asdict(x) for x in issues],"gate":asdict(gate)}
@app.post("/api/validate")
def validate(req:ValidateRequest):
    if req.mode not in {"DRAFT_INTERNAL","FINAL_RELEASE"}: raise HTTPException(400,"Modo no válido")
    _,_,issues,gate=run(req.mode); return {"issues":[asdict(x) for x in issues],"gate":asdict(gate)}
@app.get("/api/export/{kind}")
def export(kind:str,mode:str="DRAFT_INTERNAL"):
    bays,obs,issues,gate=run(mode)
    if kind=="dxf": data=build_dxf("RLS-DEMO-001","A","VALIDADO" if gate.allowed else "BLOQUEADO",40000,20000,obs,bays,gate); return Response(data,media_type="application/dxf",headers={"Content-Disposition":"attachment; filename=RLS-DEMO-001.dxf"})
    if kind=="bom": return Response(build_bom(bays),media_type="text/csv",headers={"Content-Disposition":"attachment; filename=BOM-RLS-DEMO-001.csv"})
    if kind=="plaque": return Response(build_plaque("RLS-DEMO-001","A",bays,gate),media_type="application/json",headers={"Content-Disposition":"attachment; filename=placa-carga-borrador.json"})
    raise HTTPException(404,"Exportación no disponible")
