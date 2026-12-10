from fastapi import (
    APIRouter,  
    status, 
    HTTPException
)

from app.src.config.database import DbSession
from app.src.models.user_model import UserModel
from app.src.utils.hash_password import varify_password
from app.src.schemas.auth_schema import UserLogin, LoginResponse
from app.src.access_control.authentication.jwt import encode_jwt


router = APIRouter()


@router.post("/", response_model=LoginResponse, status_code=status.HTTP_200_OK)
def login(
    data : UserLogin, 
    db : DbSession
):
    user = (
        db.query(UserModel)
        .filter(
            UserModel.email == data.email,
            UserModel.deleted_at.is_(None)
        )
        .first()
    )
    if not user:
        raise HTTPException(
            status_code = status.HTTP_401_UNAUTHORIZED,
            detail = "Data not Found"
        )

    if not varify_password(data.password, user.password):
        raise HTTPException(
            status_code = status.HTTP_401_UNAUTHORIZED,
            detail = "Data not Found"
        )

    payload = {
        "sub" : str(user.id),
        "name" : user.name,
        "email" : user.email
    }

    token = encode_jwt(payload)

    return {
        "token" : token,
        "token_type" : "bearer"
    }
