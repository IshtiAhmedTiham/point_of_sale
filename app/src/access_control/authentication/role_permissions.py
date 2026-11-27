from fastapi import (
    APIRouter, 
    status, 
    HTTPException, 
    Depends
)

from app.src.config.database import DbSession
from app.src.models.roles_model import RolesModel
from app.src.models.permissions_model import PermissionModel
from app.src.models.roles_permissions import RolePermissions
from app.src.access_control.authorization.permissions import require_permission
from app.src.schemas.role_permissions import (
    create_role_permission_form, 
    RolePermission, 
    RolePermissionResponse
)


router = APIRouter()


@router.post("/", response_model=RolePermissionResponse, status_code=status.HTTP_201_CREATED)
def create_role_permission(
    db : DbSession, 
    data : RolePermission = Depends(create_role_permission_form),
    current_user= Depends(require_permission("role_permission.create"))
):
    role = (
        db.query(RolesModel)
        .filter(RolesModel.name == data.role)
        .first()
    )
    
    permission = (
        db.query(PermissionModel)
        .filter(PermissionModel.code == data.permission)
        .first()
    )
    
    set_permission = RolePermissions(
        role_id = role.id,
        permission_id = permission.id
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