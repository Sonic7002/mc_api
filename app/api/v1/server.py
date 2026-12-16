from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ...core.name import get_name
from ...db.session import get_db
from ..dependencies.deps import get_server_service
from ...services.server_service import ServerService
from ..dependencies.auth_deps import get_current_user
from ...schema.machine import MachineRead

router = APIRouter(prefix="/server", tags=["server"])

@router.post("/", response_model=list[MachineRead])
def list_servers(User = Depends(get_current_user), db: Session =  Depends(get_db), service: ServerService = Depends(get_server_service)):
    try:
        servers = service.list_servers()
        return servers
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.post("/start/{name}")
def start_server(name: str, User = Depends(get_current_user), db: Session =  Depends(get_db), service: ServerService = Depends(get_server_service)):
    try:
        id_name = get_name(name)
        service.start_server(id_name)
        return {"message": f"Server '{name}' started successfully."}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.post("/stop/{name}")
def stop_server(name: str, User = Depends(get_current_user), db: Session =  Depends(get_db), service: ServerService = Depends(get_server_service)):
    try:
        id_name = get_name(name)
        service.stop_server(id_name)
        return {"message": f"Server '{name}' stopped successfully."}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))