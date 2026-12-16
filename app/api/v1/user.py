from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schema.user import UserRead
from ...db.session import get_db
from ..dependencies.deps import get_user_service
from ...services.user_service import UserService
from ..dependencies.auth_deps import get_current_user

router = APIRouter(prefix="/user", tags=["user"])

@router.post("/me", response_model=UserRead)
def get_current_user_info(User = Depends(get_current_user), db: Session =  Depends(get_db), service: UserService = Depends(get_user_service)):
    try:
        return User
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))