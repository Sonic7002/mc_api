from app.repos import user_repo
from app.services.user_service import UserService
from app.services.server_service import ServerService
from app.repos.user_repo import UserRepo

def get_user_service() -> UserService:
    return UserService(UserRepo())

def get_server_service() -> ServerService:
    return ServerService()