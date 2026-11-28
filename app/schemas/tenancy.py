from sqlmodel import SQLModel, Field
from uuid import UUID
from datetime import datetime
from typing import Optional
from enum import Enum

class TenancyStatus(str, Enum):
    ACTIVE = "ACTIVE"
    NOTICE_GIVEN = "NOTICE_GIVEN"
    ENDED = "ENDED"

class TenancyBase(SQLModel):
    # dynamic fields from chain hse → property → current user landlord → tenancy
    house_id: UUID = Field(foreign_key="house.id")
    tenant_id: UUID = Field(foreign_key="tenant.id")
    landlord_id: UUID
    property_id: UUID

    rent_begin: datetime
    rent_end: Optional[datetime] = None
    status: TenancyStatus = TenancyStatus.ACTIVE

    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)

class TenancyCreate(TenancyBase):
    pass

class TenancyRead(TenancyBase):
    id: UUID
