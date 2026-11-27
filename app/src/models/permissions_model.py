from datetime import datetime, timezone

from sqlalchemy.orm import relationship
from sqlalchemy import (
    Column, 
    Integer, 
    String, 
    DateTime
)

from app.src.config.database import Base


class PermissionModel(Base):
    __tablename__ = "permissions"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    code = Column(String, nullable=False, unique=True)
    module = Column(String, nullable=False)
    action = Column(String, nullable=False)
    created_at = Column(DateTime, nullable=True, default=datetime.now(timezone.utc))
    deleted_at = Column(DateTime, nullable=True, default=None)

    role_permission = relationship(
        "RolePermissions", 
        back_populates="permission"
    )

    