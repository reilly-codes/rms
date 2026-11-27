"""Soft-archive helpers for entities. Replaces hard deletes across the app.

$shortcut: archive date is now(), cache for large reports not implemented; when multiple tenants/houses are archived daily, consider set() with time() once.
"""
from sqlmodel import Session, select
from datetime import datetime
from uuid import UUID

from app.models.user import User
from app.models.property import Property
from app.models.house import House
from app.models.tenant import Tenant
from app.models.invoice import Invoice


def archive_user(session: Session, user: User) -> None:
    user.is_archived = True
    user.archived_at = datetime.now()
    session.add(user)


def archive_property(session: Session, prop: Property) -> None:
    prop.is_archived = True
    prop.archived_at = datetime.now()
    session.add(prop)


def archive_house(session: Session, house: House) -> None:
    house.is_archived = True
    house.archived_at = datetime.now()
    session.add(house)


def archive_tenant(session: Session, tenant: Tenant) -> None:
    tenant.is_archived = True
    tenant.archived_at = datetime.now()
    session.add(tenant)


def archive_invoice(session: Session, invoice: Invoice) -> None:
    invoice.is_archived = True
    invoice.archived_at = datetime.now()
    session.add(invoice)


def unarchive_tenant(session: Session, tenant: Tenant) -> None:
    tenant.is_archived = False
    tenant.archived_at = None
    session.add(tenant)
