from pydantic import BaseModel

class MachineRead(BaseModel):
    displayName: str
    state: str