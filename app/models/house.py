from sqlmodel import Field, Relationship
from uuid import UUID, uuid4
from datetime import datetime
from typing import List, TYPE_CHECKING

from app.schemas.house import HouseBase
if TYPE_CHECKING:
    from app.models.property import Property
    from app.models.tenant_unit import TenantUnit

class House(HouseBase, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.now)
    property_id: UUID = Field(foreign_key="property.id")
    is_archived: bool = Field(default=False, index=True)
    archived_at: datetime | None = Field(default=None, index=True)

    property: "Property" = Relationship(back_populates="houses")
    tenants: List["TenantUnit"] = Relationship(back_populates="house")