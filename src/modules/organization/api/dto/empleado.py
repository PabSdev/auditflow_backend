from uuid import UUID

from pydantic import BaseModel


class EmpleadoCreate(BaseModel):
    nombre: str
    apellido: str
    cargo: str
    email: str
    telefono: int


class EmpleadoUpdate(BaseModel):
    id: UUID
    nombre: str
    apellido: str
    cargo: str
    email: str
    telefono: int


class EmpleadoResponse(BaseModel):
    id: UUID
    nombre: str
    apellido: str
    cargo: str
    email: str
    telefono: int

    model_config = {"from_attributes": True}
