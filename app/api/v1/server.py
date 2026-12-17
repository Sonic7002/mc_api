from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ...core.util import get_name
from ...db.session import get_db
from ..dependencies.deps import get_server_service
from ...services.log_service import LogService
from ..dependencies.deps import get_log_service
from ...services.server_service import ServerService
from ..dependencies.auth_deps import get_current_user
from ...schema.machine import MachineRead

router = APIRouter(prefix="/server", tags=["server"])

@router.get("/list", response_model=list[MachineRead])
def list_servers(User = Depends(get_current_user), service: ServerService = Depends(get_server_service)):
    try:
        servers = service.list_servers()
        return servers
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.post("/start/{name}")
def start_server(name: str, user = Depends(get_current_user), service: ServerService = Depends(get_server_service), log_service: LogService = Depends(get_log_service),db = Depends(get_db)):
    try:
        id_name = get_name(name)
        service.start_server(id_name)
        log_service.create_log(db, user, name, "START SERVER", True, None)
        return {"message": f"Server '{name}' started successfully."}
    except ValueError as e:
        log_service.create_log(db, user, name, "START SERVER", False, str(e))
        raise HTTPException(status_code=404, detail=str(e))

@router.post("/stop/{name}")
def stop_server(name: str, user = Depends(get_current_user), db: Session =  Depends(get_db), service: ServerService = Depends(get_server_service), log_service: LogService = Depends(get_log_service)):
    try:
        id_name = get_name(name)
        service.stop_server(id_name)
        log_service.create_log(db, user, name, "STOP SERVER", True, None)
        return {"message": f"Server '{name}' stopped successfully."}
    except ValueError as e:
        log_service.create_log(db, user, name, "STOP SERVER", False, str(e))
        raise HTTPException(status_code=404, detail=str(e))