from app.models import Issue

def check_structural_verification(block: dict) -> list[Issue]:
    if not block: return [Issue('STRUCTURAL_VERIFICATION_MISSING','ERROR','structural_verification','Falta la evidencia de cálculo estructural.')]
    if block.get('state') != 'VERIFICADO' or not block.get('source_ref') or not block.get('verified_by'):
        return [Issue('STRUCTURAL_VERIFICATION_NOT_CERTIFIED','ERROR','structural_verification','El cálculo no tiene estado VERIFICADO, source_ref y técnico competente.')]
    return []

def check_signature(block: dict) -> list[Issue]:
    if not block: return [Issue('SIGNATURE_MISSING','ERROR','signature_ref','Falta el artefacto de firma/sello.')]
    if block.get('state') != 'VERIFICADA' or not block.get('artifact_sha256') or not block.get('signer_id'):
        return [Issue('SIGNATURE_NOT_VERIFIED','ERROR','signature_ref','La firma requiere estado VERIFICADA, hash del artefacto e identidad del firmante.')]
    return []

def check_normative_check(block: dict) -> list[Issue]:
    if not block: return [Issue('NORMATIVE_CHECK_MISSING','ERROR','normative_check','Falta la comprobación trazable de vigencia normativa.')]
    if block.get('state') != 'VERIFICADO' or not block.get('checked_at') or not block.get('source_ref'):
        return [Issue('NORMATIVE_CHECK_NOT_VERIFIED','ERROR','normative_check','La vigencia normativa requiere estado VERIFICADO, fecha y fuente.')]
    return []
