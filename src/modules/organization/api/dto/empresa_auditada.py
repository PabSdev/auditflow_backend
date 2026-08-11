from uuid import UUID

from pydantic import BaseModel


class AreaCreate(BaseModel):
    nombre: str


class AreaResponse(BaseModel):
    id: UUID
    orden: int
    nombre: str

    model_config = {"from_attributes": True}


class ContactoCreate(BaseModel):
    nombre: str
    cargo: str
    departamento: str
    telefono: str
    email: str


class ContactoResponse(ContactoCreate):
    id: UUID
    orden: int

    model_config = {"from_attributes": True}


class EmpresaAuditadaCreate(BaseModel):
    cif: str
    nombre: str
    direccion: str
    codigo_postal: int
    poblacion: str
    provincia: str
    areas: list[AreaCreate] = []
    contactos: list[ContactoCreate] = []


class EmpresaAuditadaUpdate(BaseModel):
    id: UUID
    cif: str
    nombre: str
    direccion: str
    codigo_postal: int
    poblacion: str
    provincia: str
    areas: list[AreaCreate] = []
    contactos: list[ContactoCreate] = []


class EmpresaAuditadaResponse(BaseModel):
    id: UUID
    cif: str
    nombre: str
    direccion: str
    codigo_postal: int
    poblacion: str
    provincia: str
    areas: list[AreaResponse] = []
    contactos: list[ContactoResponse] = []

    model_config = {"from_attributes": True}
