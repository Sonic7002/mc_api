from fastapi.security import APIKeyHeader
from requests import Session
from ...db.session import get_db
from .deps import get_user_service
from ...services.user_service import UserService
from fastapi import Depends, HTTPException, status
from ...core.security import hash_token

api_key_scheme = APIKeyHeader(name="X-API-Key", auto_error=False)

def get_current_user(api_key: str = Depends(api_key_scheme), db: Session = Depends(get_db), service: UserService = Depends(get_user_service)):
    if not api_key:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Missing API key")

    key_hash = hash_token(api_key)

    user =service.get_by_hashed_token(key_hash, db)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid API key"
        )
    return user