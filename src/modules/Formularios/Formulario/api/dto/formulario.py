from datetime import date
from uuid import UUID

from pydantic import BaseModel


class FormularioCreate(BaseModel):
    empresa_auditada_id: UUID
    empleado_auditor_id: UUID
    tipo: str
    anio: int
    fecha_presentacion: date | None = None


class FormularioUpdate(BaseModel):
    id: UUID
    empresa_auditada_id: UUID
    empleado_auditor_id: UUID
    tipo: str
    anio: int
    fecha_presentacion: date | None = None


class FormularioResponse(BaseModel):
    id: UUID
    empresa_auditada_id: UUID
    empleado_auditor_id: UUID
    tipo: str
    anio: int
    fecha_presentacion: date | None = None

    model_config = {"from_attributes": True}
