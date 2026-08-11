from uuid import UUID

from pydantic import BaseModel


class EmpresaAuditoraCreate(BaseModel):
    cif: str
    nombre: str
    razon_social: str
    cnae: str
    direccion: str
    codigo_postal: int


class EmpresaAuditoraUpdate(BaseModel):
    id: UUID
    cif: str
    nombre: str
    razon_social: str
    cnae: str
    direccion: str
    codigo_postal: int


class EmpresaAuditoraResponse(BaseModel):
    id: UUID
    cif: str
    nombre: str
    razon_social: str
    cnae: str
    direccion: str
    codigo_postal: int

    model_config = {"from_attributes": True}
