from dataclasses import dataclass
from typing import Any, Literal

SourceType = Literal["fabricante", "calculado", "estimado", "validado_tecnico"]
ValidationState = Literal["VERIFICADO", "DOCUMENTADO_NO_VALIDADO", "PENDIENTE", "CONTRADICTORIO", "RECHAZADO", "ESTIMADO"]
ExportMode = Literal["DRAFT_INTERNAL", "FINAL_RELEASE"]
BLOCKING_STATES = {"PENDIENTE", "CONTRADICTORIO", "RECHAZADO"}

@dataclass
class FieldMeta:
    value: Any; source_type: SourceType; state: ValidationState; source_ref: str; updated_by: str; updated_at: str

@dataclass
class CatalogItem:
    manufacturer_id: str; series_id: str; component_sku: str; catalog_version: str; source_ref: str; component_type: str
    width_mm: float; depth_mm: float; height_mm: float; max_load_kg: float

@dataclass
class RectObstacle:
    id: str; kind: str; x_mm: float; y_mm: float; w_mm: float; h_mm: float

@dataclass
class BaySpec:
    bay_id: str; run_id: str; x_mm: float; y_mm: float; width_mm: float; depth_mm: float; levels: int; load_per_level_kg: float
    manufacturer_id: str; series_id: str; component_sku: str; catalog_version: str; allow_cross_manufacturer: bool = False

@dataclass
class Issue:
    code: str; severity: Literal["ERROR", "WARN"]; target: str; message: str

@dataclass
class GateDecision:
    allowed: bool; mode: ExportMode; watermark: str | None; blocking_reasons: list[str]
