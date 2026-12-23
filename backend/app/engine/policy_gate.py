from app.models import BLOCKING_STATES, FieldMeta, Issue, GateDecision
MANDATORY_SOURCE_REF_FIELDS={"load_unit.max_weight_kg","floor_slab.capacity_kn_m2"}
SCOPE_EXCLUSION_BLOCKER="Emisión definitiva bloqueada: cálculo estructural certificado, firma electrónica, persistencia SQLite y verificación automática de normativa están fuera de alcance."

def evaluate_policy_gate(mode, fields:dict[str,FieldMeta], issues:list[Issue])->GateDecision:
    reasons=[]
    for key,meta in fields.items():
        if meta.state in BLOCKING_STATES: reasons.append(f"Campo '{key}' en estado bloqueante: {meta.state}")
        if key in MANDATORY_SOURCE_REF_FIELDS and not meta.source_ref.strip(): reasons.append(f"Campo crítico '{key}' sin source_ref")
    reasons += [f"[{i.code}] {i.target}: {i.message}" for i in issues if i.severity=="ERROR"]
    if mode=="DRAFT_INTERNAL": return GateDecision(True,mode,"BORRADOR INTERNO — NO APTO PARA EMISIÓN DEFINITIVA",reasons)
    reasons.append(SCOPE_EXCLUSION_BLOCKER)
    return GateDecision(not reasons,mode,None,reasons)
