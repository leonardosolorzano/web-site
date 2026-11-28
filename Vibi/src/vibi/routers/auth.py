"""Auth endpoints: register, login, refresh, logout."""

from fastapi import APIRouter, Depends, HTTPException, Request, Response
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from ..core.database import get_db
from ..core.security import create_access_token, create_refresh_token
from ..deps import clear_auth_cookies, get_current_user, set_auth_cookies
from ..models.user import User
from ..schemas.common import Message
from ..schemas.user import UserCreate, UserLogin, UserOut
from ..services import auth_service

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", response_model=UserOut, status_code=201)
async def register(data: UserCreate, response: Response, db: AsyncSession = Depends(get_db)) -> User:
    user = await auth_service.register_user(db, data)
    access, refresh = auth_service.issue_tokens(user)
    set_auth_cookies(response, access, refresh)
    return user


@router.post("/login", response_model=UserOut)
async def login(data: UserLogin, response: Response, db: AsyncSession = Depends(get_db)) -> User:
    user = await auth_service.authenticate_user(db, data)
    access, refresh = auth_service.issue_tokens(user)
    set_auth_cookies(response, access, refresh)
    return user


@router.post("/refresh", response_model=UserOut)
async def refresh(request: Request, response: Response, db: AsyncSession = Depends(get_db)) -> User:
    token = request.cookies.get("refresh_token")
    if not token:
        raise HTTPException(status_code=401, detail="missing refresh token")
    payload = _decode_or_401(token, "refresh")
    user_id = int(payload["sub"])
    res = await db.execute(select(User).where(User.id == user_id))
    user = res.scalar_one_or_none()
    if user is None:
        raise HTTPException(status_code=401, detail="user not found")

    # Rotate both tokens to limit replay windows.
    set_auth_cookies(
        response,
        create_access_token(user.id),
        create_refresh_token(user.id),
    )
    return user


@router.post("/logout", response_model=Message)
async def logout(response: Response) -> Message:
    clear_auth_cookies(response)
    return Message(message="logged out")


@router.get("/me", response_model=UserOut)
async def me(current_user: User = Depends(get_current_user)) -> User:
    """Convenience endpoint for the frontend to hydrate the session."""
    return current_user


def _decode_or_401(token: str, expected_type: str) -> dict:
    from ..core.security import is_valid_token

    payload = is_valid_token(token, expected_type)
    if payload is None or "sub" not in payload:
        raise HTTPException(status_code=401, detail="invalid or expired token")
    return payload
