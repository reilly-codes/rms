from sqlmodel import Field, Relationship
from uuid import UUID, uuid4
from datetime import datetime
from typing import List, TYPE_CHECKING

from app.schemas.house import HouseBase
if TYPE_CHECKING:
    from app.models.property import Property
    from app.models.tenant_unit import TenantUnit
    from app.models.tenancy import Tenancy

class House(HouseBase, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.now)
    property_id: UUID = Field(foreign_key="property.id", index=True)
    name: str = Field(index=True, unique=False, sa_column_kwargs={"unique": False})  # will add per-property unique via migration/application logic only
    is_archived: bool = Field(default=False, index=True)
    archived_at: datetime | None = Field(default=None, index=True)

    property: "Property" = Relationship(back_populates="houses")
    tenants: List["TenantUnit"] = Relationship(back_populates="house")
    tenancies: List["Tenancy"] = Relationship(back_populates="house")