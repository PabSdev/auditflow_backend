"""Entidad Formulario (Instancia del Informe)."""

from dataclasses import dataclass, field
from datetime import date
from uuid import UUID, uuid4


@dataclass
class Formulario:
    """Instancia principal del informe de auditoría."""

    empresa_auditada_id: UUID
    empleado_auditor_id: UUID
    tipo: str
    anio: int
    fecha_presentacion: date | None = None
    id: UUID = field(default_factory=uuid4)
