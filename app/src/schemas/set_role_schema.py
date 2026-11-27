from typing import Optional
from datetime import datetime, timezone

from fastapi import Form
from pydantic import BaseModel


class SetRole(BaseModel):
    name : str
    description : str
    status : Optional[str] = "Active"


def create_role_form(
    name : str = Form(...),
    description : str = Form(...),
    status : str = Form(...)        
):
    return SetRole(
        name=name,
        description=description,
        status=status
    )


class RoleResponse(BaseModel):
    id : int
    name : str
    description : str
    status : Optional[str] = "Active"
    created_at : Optional[datetime] = datetime.now(timezone.utc)
    deleted_at : Optional[datetime] = None
