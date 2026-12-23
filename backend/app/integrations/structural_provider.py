from __future__ import annotations
import os
from dataclasses import dataclass
from typing import Any
import httpx

@dataclass
class StructuralResult:
    state: str
    source_ref: str
    verified_by: str
    provider: str
    result_ref: str | None = None

class StructuralProviderError(RuntimeError): pass

class StructuralProvider:
    def verify(self, project: dict[str, Any]) -> StructuralResult: raise NotImplementedError

class HttpStructuralProvider(StructuralProvider):
    """Adapter genérico. El proveedor externo debe devolver evidencia firmada o verificable."""
    def __init__(self, base_url: str | None = None, token: str | None = None, timeout: float = 30):
        self.base_url=base_url or os.getenv('STRUCTURAL_PROVIDER_URL')
        self.token=token or os.getenv('STRUCTURAL_PROVIDER_TOKEN')
        self.timeout=timeout
    def verify(self, project: dict[str, Any]) -> StructuralResult:
        if not self.base_url or not self.token: raise StructuralProviderError('Configure STRUCTURAL_PROVIDER_URL y STRUCTURAL_PROVIDER_TOKEN.')
        response=httpx.post(f'{self.base_url.rstrip("/")}/v1/verify',json={'project':project},headers={'Authorization':f'Bearer {self.token}'},timeout=self.timeout)
        response.raise_for_status(); data=response.json()
        required={'state','source_ref','verified_by','provider'}
        if not required.issubset(data) or data['state']!='VERIFICADO': raise StructuralProviderError('El proveedor no devolvió evidencia estructural verificable.')
        return StructuralResult(**{k:data.get(k) for k in StructuralResult.__dataclass_fields__})
