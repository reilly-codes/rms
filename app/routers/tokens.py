# app/routers/tokens.py
from fastapi import APIRouter, status, HTTPException, Response, Request, Depends, Form
from typing import Annotated

from app.core.database import SessionDep
from sqlmodel import select
from app.core.security import (
    create_access_token,
    create_refresh_token,
    set_auth_cookies,
    set_access_cookie,
    clear_auth_cookies,
)
from app.services.auth_service import (  # added get_current_user
    AuthService,
    issue_access_token_from_refresh,
    get_current_user,
)
from app.schemas.user import LoginRequest, UserPublic

router = APIRouter(
    prefix="/token",
    tags=["Tokens"]
)

@router.post("/", response_model=UserPublic)
async def login_for_access_token(
    session: SessionDep,
    response: Response,
    username: str = Form(...),
    password: str = Form(...),
):
    # Authenticate user credentials using the new AuthService
    user = AuthService.authenticate_user(session, username, password)

    if not user:
        # Increment failed login attempts and lock out after 5 failures
        from app.models.user import User as UserModel
        from datetime import datetime, timedelta
        usr = session.exec(select(UserModel).where(UserModel.email == username)).first()
        if usr:
            usr.failed_logins = (usr.failed_logins or 0) + 1
            if usr.failed_logins >= 5:
                usr.locked_until = datetime.utcnow() + timedelta(minutes=15)
            session.add(usr)
            session.commit()
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect Login details",
        )

    # Convert UUIDs to strings in token payloads safely
    token_payload = {"sub": str(user.id), "role_id": user.role_id}
    access_token = create_access_token(data=token_payload)
    refresh_token = create_refresh_token(data=token_payload)

    set_auth_cookies(response, access_token, refresh_token)

    return user

@router.post("/refresh", response_model=UserPublic)
async def refresh_access_token(
    request: Request,
    session: SessionDep,
    response: Response,
):
    # Renew access token using our updated dependency layer
    new_access_token, user = issue_access_token_from_refresh(request, session)

    # Refresh cookie is left untouched here — it keeps its own 24h lifetime
    # from login, independent of how many times the access token gets renewed.
    set_access_cookie(response, new_access_token)

    return user

from app.models.user import User as UserModel

@router.post("/logout")
async def logout(response: Response):
    clear_auth_cookies(response)
    return {"message": "Logged out successfully"}

@router.post("/revoke")
async def revoke_refresh_token(response: Response, request: Request, current_user: Annotated[UserModel, Depends(get_current_user)]):
    # Simple revocation: clear auth cookies so refresh token cannot be used
    clear_auth_cookies(response)
    return {"message": "Refresh token revoked"}