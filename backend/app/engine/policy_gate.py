from app.models import BLOCKING_STATES, FieldMeta, Issue, GateDecision
from app.engine.evidence_checks import check_structural_verification, check_signature, check_normative_check
MANDATORY_SOURCE_REF_FIELDS={"load_unit.max_weight_kg","floor_slab.capacity_kn_m2"}

def evaluate_policy_gate(mode, fields:dict[str,FieldMeta], issues:list[Issue], structural_verification=None, signature_ref=None, normative_check=None)->GateDecision:
    reasons=[]
    for key,meta in fields.items():
        if meta.state in BLOCKING_STATES: reasons.append(f"Campo '{key}' en estado bloqueante: {meta.state}")
        if key in MANDATORY_SOURCE_REF_FIELDS and not meta.source_ref.strip(): reasons.append(f"Campo crítico '{key}' sin source_ref")
    reasons += [f"[{i.code}] {i.target}: {i.message}" for i in issues if i.severity=="ERROR"]
    if mode=="FINAL_RELEASE":
        evidence = check_structural_verification(structural_verification)+check_signature(signature_ref)+check_normative_check(normative_check)
        reasons += [f"[{i.code}] {i.target}: {i.message}" for i in evidence]
    if mode=="DRAFT_INTERNAL": return GateDecision(True,mode,"BORRADOR INTERNO — NO APTO PARA EMISIÓN DEFINITIVA",reasons)
    return GateDecision(not reasons,mode,None,reasons)
