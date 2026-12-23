from __future__ import annotations
import csv, hashlib, io, json
from dataclasses import asdict
from app.models import CatalogItem

def import_catalog(content: bytes, filename: str, source_ref: str, catalog_version: str) -> tuple[list[CatalogItem], str]:
    digest=hashlib.sha256(content).hexdigest(); rows=[]
    if filename.lower().endswith('.json'):
        rows=json.loads(content.decode('utf-8'))
    else:
        rows=list(csv.DictReader(io.StringIO(content.decode('utf-8-sig'))))
    items=[]
    required={'manufacturer_id','series_id','component_sku','component_type','width_mm','depth_mm','height_mm','max_load_kg'}
    for row in rows:
        if not required.issubset(row): raise ValueError(f'Catálogo incompleto; faltan columnas: {sorted(required-set(row))}')
        items.append(CatalogItem(row['manufacturer_id'],row['series_id'],row['component_sku'],catalog_version,source_ref,row['component_type'],float(row['width_mm']),float(row['depth_mm']),float(row['height_mm']),float(row['max_load_kg'])))
    if not items: raise ValueError('El catálogo no contiene componentes.')
    return items,digest
