from pydantic import BaseModel
from uuid import UUID

class UserRead(BaseModel):
    id: UUID
    name: str