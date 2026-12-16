from app.services.user_service import UserService
from app.services.server_service import ServerService
from app.services.log_service import LogService
from app.repos.log_repo import LogRepo
from app.repos.user_repo import UserRepo

def get_user_service() -> UserService:
    return UserService(UserRepo())

def get_log_service() -> LogService:
    return LogService(LogRepo())

def get_server_service() -> ServerService:
    return ServerService()