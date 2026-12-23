from app.engine.catalog_guard import check_manufacturer_isolation
from app.engine.collision_verifier import check_collisions_and_clearances
from app.engine.policy_gate import evaluate_policy_gate
from app.models import BaySpec,CatalogItem,FieldMeta,RectObstacle

def catalog(): return [CatalogItem("MFR-A","SER-1","SKU-A1","2026.1","CAT-A","BASTIDOR",2700,1100,9000,3000),CatalogItem("MFR-B","SER-2","SKU-B1","2026.1","CAT-B","BASTIDOR",2700,1100,9000,3000)]
def fields(): return {"load_unit.max_weight_kg":FieldMeta(1200,"fabricante","VERIFICADO","DOC","ot","now"),"floor_slab.capacity_kn_m2":FieldMeta(50,"validado_tecnico","VERIFICADO","SOLERA","ot","now")}
def bay(id,run,mfr="MFR-A",series="SER-1",sku="SKU-A1"): return BaySpec(id,run,1000,3000,2700,1100,4,2400,mfr,series,sku,"2026.1")
def test_mixed_manufacturers_blocks_final_export():
    issues=check_manufacturer_isolation([bay("V1","C1"),bay("V2","C1","MFR-B","SER-2","SKU-B1")],catalog()); assert any(i.code=="MIXED_MANUFACTURER_IN_RUN" and i.severity=="ERROR" for i in issues); assert not evaluate_policy_gate("FINAL_RELEASE",fields(),issues).allowed
def test_collision_with_pillar_blocks_final_export():
    issues=check_collisions_and_clearances([bay("V1","C1")],[RectObstacle("P1","PILAR",2500,3200,600,600)],40000,20000,500,3200); assert any(i.code=="COLLISION_OBSTACLE" for i in issues); assert not evaluate_policy_gate("FINAL_RELEASE",fields(),issues).allowed
def test_pending_field_blocks_final_export():
    f=fields(); f["floor_slab.capacity_kn_m2"].state="PENDIENTE"; g=evaluate_policy_gate("FINAL_RELEASE",f,[]); assert not g.allowed and any("PENDIENTE" in x for x in g.blocking_reasons)
def test_draft_export_allowed_with_watermark():
    f=fields(); f["floor_slab.capacity_kn_m2"].state="PENDIENTE"; g=evaluate_policy_gate("DRAFT_INTERNAL",f,[]); assert g.allowed and g.watermark
