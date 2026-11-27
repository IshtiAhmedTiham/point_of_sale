from fastapi import (
    APIRouter, 
    status, 
    HTTPException, 
    Depends
)

from app.src.config.database import DbSession
from app.src.models.permissions_model import PermissionModel
from app.src.access_control.authorization.permissions import require_permission
from app.src.schemas.set_permission_schema import (
    create_permission_form, 
    SetPermission, 
    PermissionResponse
)


router = APIRouter()


@router.post("/", response_model=PermissionResponse, status_code=status.HTTP_201_CREATED)
def create_permission(
    db : DbSession, 
    data : SetPermission = Depends(create_permission_form),
    current_user= Depends(require_permission("permission.create"))
):
    set_permission = PermissionModel(
        name = data.name,
        code = data.code,
        module = data.module,
        action = data.action
    )

    try:
        db.add(set_permission)
        db.commit()
        db.refresh(set_permission)

    except Exception as error:
        HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Error = {error}"
        )

    return set_permission