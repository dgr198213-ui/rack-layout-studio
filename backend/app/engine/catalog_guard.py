from app.models import BaySpec, CatalogItem, Issue

def check_manufacturer_isolation(bays: list[BaySpec], catalog: list[CatalogItem]) -> list[Issue]:
    issues=[]; index={(c.manufacturer_id,c.series_id,c.component_sku,c.catalog_version):c for c in catalog}; runs={}
    for bay in bays:
        key=(bay.manufacturer_id,bay.series_id,bay.component_sku,bay.catalog_version)
        if key not in index:
            issues.append(Issue("CAT_MISSING_REF","ERROR",bay.bay_id,f"Referencia no encontrada en catálogo: {key}"))
        runs.setdefault(bay.run_id,set()).add(bay.manufacturer_id)
    for run_id, manufacturers in runs.items():
        if len(manufacturers)>1:
            mixed=[b for b in bays if b.run_id==run_id]; authorized=all(b.allow_cross_manufacturer for b in mixed)
            issues.append(Issue("MIXED_MANUFACTURER_IN_RUN","WARN" if authorized else "ERROR",run_id,f"Calle '{run_id}' mezcla fabricantes {sorted(manufacturers)} sin equivalencia automática."))
    return issues
