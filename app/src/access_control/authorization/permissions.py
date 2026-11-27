from fastapi import (
    Depends, 
    HTTPException, 
    status
)

from app.src.access_control.authentication.dependencies import get_current_user


def require_permission(permission: str):

    def checker(current_user=Depends(get_current_user)):
        permissions = set()

        for rp in current_user.role.role_permission:
            permissions.add(rp.permission.code)

        if permission not in permissions:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Permission Denied"
            )

        return current_user

    return checker
