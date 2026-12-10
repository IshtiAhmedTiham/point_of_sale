from fastapi import (
    APIRouter, 
    status, 
    HTTPException, 
    Depends
)

from app.src.config.database import DbSession
from app.src.models.roles_model import RolesModel
from app.src.access_control.authorization.permissions import require_permission
from app.src.schemas.set_role_schema import (
    create_role_form, 
    SetRole, 
    RoleResponse
)


router = APIRouter()


@router.post("/", response_model=RoleResponse, status_code=status.HTTP_201_CREATED)
def create_role(
    db : DbSession, 
    data : SetRole = Depends(create_role_form),
    current_user= Depends(require_permission("role.create"))

):
    set_role = RolesModel(
        name = data.name,
        description = data.description,
        status = data.status
    )

    try:
        db.add(set_role)
        db.commit()
        db.refresh(set_role)
    
    except Exception as error:
        HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Error = {error}"
        )

    return set_role