# app/routers/property_settings.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import select
from typing import Annotated
from uuid import UUID

from app.core.database import SessionDep
from app.core.roles import require_landlord
from app.services.auth_service import get_current_active_user
from app.models.user import User
from app.models.property_settings import PropertySettings
from app.models.property import Property
from app.schemas.property_settings import PropertySettingsCreate, PropertySettingsUpdate, PropertySettingsRead

router = APIRouter(
    prefix="/properties",
    tags=["Property Settings"],
    dependencies=[Depends(get_current_active_user)],
)

def get_property(property_id: UUID, session: SessionDep, current_user: Annotated["User", Depends(require_landlord)]):
    stmt = select(Property).where(Property.id == property_id, Property.landlord_id == current_user.id)
    prop = session.exec(stmt).first()
    if not prop:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Property not found")
    return prop

@router.get("/{property_id}/settings", response_model=PropertySettingsRead)
async def read_settings(
    property_id: UUID,
    session: SessionDep,
    current_user: Annotated["User", Depends(require_landlord)],
):
    prop = get_property(property_id, session, current_user)
    settings = session.get(PropertySettings, prop.id)
    if not settings:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Settings not found")
    return settings

@router.patch("/{property_id}/settings", response_model=PropertySettingsRead)
async def update_settings(
    property_id: UUID,
    settings_update: PropertySettingsUpdate,
    session: SessionDep,
    current_user: Annotated["User", Depends(require_landlord)],
):
    prop = get_property(property_id, session, current_user)
    settings = session.get(PropertySettings, prop.id)
    if not settings:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Settings not found")
    update_data = settings_update.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(settings, key, value)
    session.add(settings)
    session.commit()
    session.refresh(settings)
    return settings
