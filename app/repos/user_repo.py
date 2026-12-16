from uuid import UUID
from sqlalchemy.orm import Session
from ..models.user import User

class UserRepo:
    def get_by_hashed_token(self, db: Session, hashed_token: str) -> User | None:
        return db.query(User).filter(User.hashed_token == hashed_token).first()