from typing import Optional
from datetime import datetime, timezone

from fastapi import Form
from pydantic import BaseModel


class RolePermission(BaseModel):
    role : str
    permission : str


def create_role_permission_form(
    role : str = Form(...),
    permission : str = Form(...) 
):
    return RolePermission(
        role=role,
        permission=permission
    )


class RolePermissionResponse(BaseModel):
    id : int
    role_id : int
    permission_id : int

