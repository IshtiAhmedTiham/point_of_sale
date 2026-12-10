from fastapi import (
    Depends, 
    status, 
    HTTPException
)

from app.src.config.database import get_db
from app.src.models.user_model import UserModel
from app.src.models.roles_model import RolesModel
from sqlalchemy.orm import Session, selectinload
from app.src.access_control.authentication.jwt import oauth2_schema, decode_jwt


def get_current_user(
    token = Depends(oauth2_schema), 
    db : Session = Depends(get_db)
):
    payload = decode_jwt(token)

    user_id = int(payload["sub"])
    user = (
        db.query(UserModel)
        .filter(
            UserModel.id == int(user_id),
            UserModel.deleted_at.is_(None)
        )
        .options(
            selectinload(UserModel.role)
            .selectinload(RolesModel.role_permission)
        )
        .first()
    )

    if not user:
        raise HTTPException(
            status_code = status.HTTP_401_UNAUTHORIZED,
            detail = "Data not Found"
        )

    return user
