from typing import Optional
from datetime import datetime, timezone

from fastapi import Form
from pydantic import BaseModel


class SetPermission(BaseModel):
    name : str
    code : str
    module : str
    action : str


def create_permission_form(
    name : str = Form(...),
    code : str = Form(...),
    module : str = Form(...),
    action : str = Form(...)    
):
    return SetPermission(
        name=name,
        code=code,
        module=module,
        action=action
    )


class PermissionResponse(BaseModel):
    id : int
    name : str
    code : str
    module : str
    action : str
    created_at : Optional[datetime] = datetime.now(timezone.utc)
    deleted_at : Optional[datetime] = None
