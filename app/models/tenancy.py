from sqlmodel import Field, Relationship
from uuid import UUID, uuid4
from datetime import datetime
from typing import List, TYPE_CHECKING
from enum import Enum

from app.schemas.tenancy import TenancyBase

if TYPE_CHECKING:
    from app.models.house import House
    from app.models.tenant import Tenant

class TenancyStatus(str, Enum):
    ACTIVE = "ACTIVE"
    NOTICE_GIVEN = "NOTICE_GIVEN"
    ENDED = "ENDED"

class Tenancy(TenancyBase, table=True):
    __tablename__ = "tenancy"

    id: UUID = Field(default_factory=uuid4, primary_key=True, index=True)
    date_created: datetime = Field(default_factory=datetime.now)
    date_updated: datetime = Field(default_factory=datetime.now)

    # foreign keys
    house_id: UUID = Field(foreign_key="house.id")
    tenant_id: UUID = Field(foreign_key="tenant.id")

    # landlord property fast filters
    landlord_id: UUID = Field(index=True)
    property_id: UUID = Field(index=True)

    # Archived fields
    is_archived: bool = Field(default=False, index=True)
    archived_at: datetime | None = Field(default=None, index=True)

    house: "House" = Relationship(back_populates="tenancies")
    tenant: "Tenant" = Relationship(back_populates="tenancies")
