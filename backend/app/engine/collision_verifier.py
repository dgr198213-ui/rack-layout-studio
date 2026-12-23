from app.models import BaySpec, Issue, RectObstacle

def _overlap(ax,ay,aw,ah,bx,by,bw,bh): return ax<bx+bw and ax+aw>bx and ay<by+bh and ay+ah>by

def check_collisions_and_clearances(bays:list[BaySpec], obstacles:list[RectObstacle], hall_w_mm:float, hall_h_mm:float, min_setback_mm:float, working_aisle_mm:float)->list[Issue]:
    issues=[]
    for bay in bays:
        if bay.x_mm<min_setback_mm or bay.y_mm<min_setback_mm or bay.x_mm+bay.width_mm>hall_w_mm-min_setback_mm or bay.y_mm+bay.depth_mm>hall_h_mm-min_setback_mm:
            issues.append(Issue("SETBACK_VIOLATION","ERROR",bay.bay_id,f"Retranqueo insuficiente ({min_setback_mm:.0f} mm)."))
        for obs in obstacles:
            if _overlap(bay.x_mm,bay.y_mm,bay.width_mm,bay.depth_mm,obs.x_mm,obs.y_mm,obs.w_mm,obs.h_mm): issues.append(Issue("COLLISION_OBSTACLE","ERROR",bay.bay_id,f"Colisión con {obs.kind} '{obs.id}'."))
    runs=sorted({(b.run_id,b.y_mm,b.depth_mm) for b in bays},key=lambda x:x[1])
    for a,b in zip(runs,runs[1:]):
        gap=b[1]-(a[1]+a[2])
        if 0<=gap<working_aisle_mm: issues.append(Issue("AISLE_WIDTH_INSUFFICIENT","ERROR",f"{a[0]}<->{b[0]}",f"Pasillo {gap:.0f} mm menor al requerido ({working_aisle_mm:.0f} mm)."))
    return issues
