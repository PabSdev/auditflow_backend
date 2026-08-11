"""Entidad FormularioO1."""

from dataclasses import dataclass, field
from uuid import UUID, uuid4


@dataclass
class FormularioO1:
    """Formulario O-1 de auditoría."""

    numero: int
    tic: bool
    denominacion: str
    volumen: float
    formulario_id: UUID
    id: UUID = field(default_factory=uuid4)
