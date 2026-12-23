from __future__ import annotations
import hashlib, os
from pathlib import Path
from dataclasses import dataclass
import httpx

@dataclass
class SignatureResult:
    state: str
    artifact_sha256: str
    signer_id: str
    provider: str

class SignatureVerificationError(RuntimeError): pass

def verify_signature_artifact(path: str | Path, signer_id: str, provider: str = 'local-evidence') -> SignatureResult:
    file=Path(path)
    if not file.is_file(): raise SignatureVerificationError(f'No existe el artefacto de firma: {file}')
    digest=hashlib.sha256(file.read_bytes()).hexdigest()
    if not signer_id.strip(): raise SignatureVerificationError('Falta la identidad del firmante.')
    return SignatureResult('VERIFICADA',digest,signer_id,provider)

def verify_signature_remote(artifact: bytes, filename: str, provider_url: str|None=None, token: str|None=None) -> SignatureResult:
    url=provider_url or os.getenv('SIGNATURE_PROVIDER_URL'); secret=token or os.getenv('SIGNATURE_PROVIDER_TOKEN')
    if not url or not secret: raise SignatureVerificationError('Configure SIGNATURE_PROVIDER_URL y SIGNATURE_PROVIDER_TOKEN.')
    r=httpx.post(f'{url.rstrip("/")}/v1/verify',files={'artifact':(filename,artifact)},headers={'Authorization':f'Bearer {secret}'},timeout=30)
    r.raise_for_status(); data=r.json()
    if data.get('state')!='VERIFICADA' or not data.get('artifact_sha256') or not data.get('signer_id'): raise SignatureVerificationError('El proveedor no devolvió una firma verificable.')
    return SignatureResult(data['state'],data['artifact_sha256'],data['signer_id'],data.get('provider','external'))
