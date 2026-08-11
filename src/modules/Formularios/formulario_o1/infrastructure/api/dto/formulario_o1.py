from uuid import UUID

from pydantic import BaseModel


class FormularioO1Create(BaseModel):
    numero: int
    tic: bool
    denominacion: str
    volumen: float
    formulario_id: UUID


class FormularioO1Update(BaseModel):
    id: UUID
    numero: int
    tic: bool
    denominacion: str
    volumen: float
    formulario_id: UUID


class FormularioO1Response(BaseModel):
    id: UUID
    formulario_id: UUID
    numero: int
    tic: bool
    denominacion: str
    volumen: float

    model_config = {"from_attributes": True}
