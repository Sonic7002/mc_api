from uuid import UUID
from sqlalchemy.orm import Session
from ..models.logs import Log
from ..models.user import User

class LogRepo:
    def create_log(self, db: Session, user: User, server_name: str, action: str, success: bool, error_msg: str|None) -> Log:
        log = Log(name=user.name, name_id=user.id, server_name=server_name, action=action, success=success, error_msg=error_msg)
        db.add(log)
        db.commit()
        db.refresh(log)
        return log