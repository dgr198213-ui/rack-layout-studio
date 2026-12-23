import csv, io
def build_bom(bays):
    out=io.StringIO(); w=csv.writer(out); w.writerow(["bay_id","run_id","manufacturer_id","series_id","component_sku","catalog_version","levels","load_per_level_kg"])
    for b in bays: w.writerow([b.bay_id,b.run_id,b.manufacturer_id,b.series_id,b.component_sku,b.catalog_version,b.levels,b.load_per_level_kg])
    return out.getvalue()
