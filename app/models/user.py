from sqlmodel import Field, Relationship
from uuid import UUID, uuid4
from datetime import datetime
from typing import List, TYPE_CHECKING
from pydantic import field_validator


from app.schemas.user import UserBase
if TYPE_CHECKING:
    from app.models.property import Property


class User(UserBase, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    hashed_password: str
    tel: str = Field(..., unique=True, index=True)
    disabled: bool = False  # deprecated, use locked_until
    failed_logins: int = Field(default=0, index=True)
    locked_until: datetime | None = Field(default=None, index=True)
    created_at: datetime = Field(default_factory=datetime.now)
    landlord_id: str | None = Field(foreign_key="user.id", default=None, index=True)
    is_archived: bool = Field(default=False, index=True)
    archived_at: datetime | None = Field(default=None, index=True)

    @field_validator('id', 'landlord_id', mode='before')
    def _stringify_uuid(cls, v):
        return str(v) if isinstance(v, UUID) else v

    properties: List["Property"] = Relationship(back_populates="landlord")
