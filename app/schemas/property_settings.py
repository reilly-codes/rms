from sqlmodel import SQLModel, Field
from typing import Optional

class PropertySettingsBase(SQLModel):
    billing_day: int
    payment_period_days: int
    reminder_period_days: int
    water_method: str
    water_rate_cents: int
    line_types_on: str

class PropertySettingsCreate(PropertySettingsBase):
    pass

class PropertySettingsUpdate(SQLModel):
    billing_day: Optional[int] = None
    payment_period_days: Optional[int] = None
    reminder_period_days: Optional[int] = None
    water_method: Optional[str] = None
    water_rate_cents: Optional[int] = None
    line_types_on: Optional[str] = None

class PropertySettingsRead(PropertySettingsBase):
    property_id: str
