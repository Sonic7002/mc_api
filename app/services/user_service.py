from sqlalchemy.orm import Session
from ..models.user import User
from ..repos.user_repo import UserRepo

class UserService:
    def __init__(self, repo: UserRepo):
        self.repo = repo

    def get_by_hashed_token(self, hashed_token: str, db: Session) -> User | None:
        return self.repo.get_by_hashed_token(db, hashed_token)
