from datetime import datetime, timezone

from sqlalchemy.orm import relationship
from sqlalchemy import (
    Column, 
    Integer, 
    String, 
    DateTime
)

from app.src.config.database import Base


class RolesModel(Base):
    __tablename__ = "roles"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, unique=True)
    description = Column(String, nullable=False)
    status = Column(String, nullable=False, default="Active")
    created_at = Column(DateTime, nullable=True, default=datetime.now(timezone.utc))
    deleted_at = Column(DateTime, nullable=True, default=None)

    user_role = relationship(
        "UserModel", 
        back_populates="role"
    )
    
    role_permission = relationship(
        "RolePermissions", 
        back_populates="role"
    )