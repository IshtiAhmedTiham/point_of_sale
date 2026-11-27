from sqlalchemy.orm import relationship
from sqlalchemy import (
    Column, 
    Integer, 
    ForeignKey
)

from app.src.config.database import Base


class RolePermissions(Base):
    __tablename__ = "role_permissions"

    id = Column(Integer, primary_key=True, index=True)
    role_id = Column(Integer, ForeignKey("roles.id"), nullable=False)
    permission_id = Column(Integer, ForeignKey("permissions.id"), nullable=False)

    role = relationship(
        "RolesModel", 
        back_populates="role_permission"
    )

    permission = relationship(
        "PermissionModel", 
        back_populates="role_permission"
    )
    
    