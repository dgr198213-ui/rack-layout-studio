from __future__ import annotations
from enum import StrEnum

class ProjectRole(StrEnum): VIEWER='VIEWER'; DESIGNER='DESIGNER'; REVIEWER='REVIEWER'; ADMIN='ADMIN'
PERMISSIONS={'VIEWER':{'read'},'DESIGNER':{'read','edit','export_draft'},'REVIEWER':{'read','edit','export_draft','review'},'ADMIN':{'read','edit','export_draft','review','manage_members','release'}}

def can(role: ProjectRole|str, permission: str)->bool: return permission in PERMISSIONS.get(str(role),set())
def require(role: ProjectRole|str, permission: str):
    if not can(role,permission): raise PermissionError(f'El rol {role} no tiene permiso: {permission}')
