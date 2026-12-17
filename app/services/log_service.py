from sqlalchemy.orm import Session
from ..models.logs import Log
from ..repos.log_repo import LogRepo
from ..models.user import User

class LogService:
    def __init__(self, repo: LogRepo):
        self.repo = repo

    def create_log(self, db: Session, user: User, server_name: str, action: str, success: bool, error_msg: str|None) -> Log:
        try:
            return self.repo.create_log(db, user, server_name, action, success, error_msg)
        except Exception as e:
            raise ValueError(f"Error creating log: {e}")
