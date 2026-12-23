from app.engine.policy_gate import evaluate_policy_gate
from app.models import FieldMeta

def fields(): return {'load_unit.max_weight_kg':FieldMeta(1200,'fabricante','VERIFICADO','DOC','ot','now'),'floor_slab.capacity_kn_m2':FieldMeta(50,'validado_tecnico','VERIFICADO','SOLERA','ot','now')}
def complete(): return {'state':'VERIFICADO','source_ref':'CALC-2026-01','verified_by':'TEC-001'}, {'state':'VERIFICADA','artifact_sha256':'a'*64,'signer_id':'TEC-001'}, {'state':'VERIFICADO','checked_at':'2026-12-23T00:00:00Z','source_ref':'BOE-REF-01'}
def test_final_release_requires_reintegrated_evidence():
    g=evaluate_policy_gate('FINAL_RELEASE',fields(),[]); assert not g.allowed; assert any('STRUCTURAL_VERIFICATION_MISSING' in x for x in g.blocking_reasons)
def test_complete_evidence_allows_gate():
    s, sig, n=complete(); g=evaluate_policy_gate('FINAL_RELEASE',fields(),[],structural_verification=s,signature_ref=sig,normative_check=n); assert g.allowed
