from sqlmodel import SQLModel, Field, Relationship
from typing import Optional

class PropertySettings(SQLModel, table=True):
    """Settings per property, landlord-controlled."""
    property_id: str = Field(foreign_key="property.id", primary_key=True)
    billing_day: int = Field(nullable=False)
    payment_period_days: int = Field(nullable=False)
    reminder_period_days: int = Field(nullable=False)
    water_method: str = Field(nullable=False)  # could be enum, stored as string
    water_rate_cents: int = Field(nullable=False)
    line_types_on: str = Field(nullable=False)  # comma‑separated LineType list for simplicity
    # audit fields
    updated_by: Optional[str] = None
    updated_at: Optional[str] = None

    property: "Property" = Relationship(back_populates="settings")
