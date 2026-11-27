from sqlmodel import Field, Relationship
from uuid import uuid4, UUID
from datetime import datetime
from typing import List, TYPE_CHECKING

from app.schemas.invoice import InvoiceBase
if TYPE_CHECKING:
    from app.models.tenant_unit import TenantUnit
    from app.models.utility import UtilityBill
    from app.models.payment import Payment

class Invoice(InvoiceBase, table=True):
    id: UUID | None = Field(default_factory=uuid4, primary_key=True)
    comments: str | None
    is_archived: bool = Field(default=False, index=True)
    archived_at: datetime | None = Field(default=None, index=True)

    payments: List["Payment"] = Relationship(back_populates="invoice")
    utilities: List["UtilityBill"] = Relationship(back_populates="invoice", cascade_delete=True)
    tenant_unit: "TenantUnit" = Relationship(back_populates="invoices")