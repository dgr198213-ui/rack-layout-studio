import json
def build_plaque(project_id,rev,bays,gate):
    return json.dumps({"project_id":project_id,"revision":rev,"status":"BORRADOR_INTERNO","warning":"NO VALIDADO — PENDIENTE DE FIRMA DE TÉCNICO COMPETENTE","watermark":gate.watermark,"bays":[{"bay_id":b.bay_id,"load_per_level_kg":b.load_per_level_kg,"levels":b.levels} for b in bays]},ensure_ascii=False,indent=2)
