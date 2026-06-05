from sqlalchemy import Column, ForeignKey, Integer, String, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime

from app.database.connection import Base


class Organization(Base):
    __tablename__ = "organizations"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(255), nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow)

    users = relationship(
        "User",
        back_populates="organization"
    )

class Role(Base):
    __tablename__ = "roles"

    id = Column(Integer, primary_key=True)

    name = Column(String(50), unique=True)

    users = relationship(
        "User",
        back_populates="role"
    )

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)

    organization_id = Column(
        Integer,
        ForeignKey("organizations.id")
    )

    role_id = Column(
        Integer,
        ForeignKey("roles.id")
    )

    name = Column(String(100))

    email = Column(
        String(255),
        unique=True,
        nullable=False
    )

    password_hash = Column(String(255))

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    organization = relationship(
        "Organization",
        back_populates="users"
    )

    role = relationship(
        "Role",
        back_populates="users"
    )