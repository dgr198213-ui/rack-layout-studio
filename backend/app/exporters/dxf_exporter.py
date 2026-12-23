import io
import ezdxf
from app.models import BaySpec, RectObstacle, GateDecision
LAYERS=["E-NAVE","E-EXCLUSIONES","R-BASTIDORES","R-LARGUEROS","R-CARGAS","C-PASILLOS","A-COTAS","A-CAJETIN"]
def build_dxf(project_id,rev,validation_state,hall_w_mm,hall_h_mm,obstacles,bays,gate)->str:
    doc=ezdxf.new("R2013"); msp=doc.modelspace()
    for layer in LAYERS:
        if layer not in doc.layers: doc.layers.add(layer)
    msp.add_lwpolyline([(0,0),(hall_w_mm,0),(hall_w_mm,hall_h_mm),(0,hall_h_mm),(0,0)],dxfattribs={"layer":"E-NAVE"})
    for o in obstacles:
        msp.add_lwpolyline([(o.x_mm,o.y_mm),(o.x_mm+o.w_mm,o.y_mm),(o.x_mm+o.w_mm,o.y_mm+o.h_mm),(o.x_mm,o.y_mm+o.h_mm),(o.x_mm,o.y_mm)],dxfattribs={"layer":"E-EXCLUSIONES"})
    for b in bays:
        msp.add_lwpolyline([(b.x_mm,b.y_mm),(b.x_mm+b.width_mm,b.y_mm),(b.x_mm+b.width_mm,b.y_mm+b.depth_mm),(b.x_mm,b.y_mm+b.depth_mm),(b.x_mm,b.y_mm)],dxfattribs={"layer":"R-BASTIDORES"})
        msp.add_text(f"{b.bay_id} | {b.manufacturer_id} | {b.catalog_version}",dxfattribs={"layer":"R-LARGUEROS","height":120}).set_placement((b.x_mm,b.y_mm+b.depth_mm+100))
    text=f"PROYECTO: {project_id} | REV: {rev} | ESTADO: {validation_state}"
    if gate.watermark: text+=f" | {gate.watermark}"
    msp.add_text(text,dxfattribs={"layer":"A-CAJETIN","height":180}).set_placement((0,-500))
    buf=io.StringIO(); doc.write(buf); return buf.getvalue()
