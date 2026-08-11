"""Entidad Empleado."""

from dataclasses import dataclass, field
from uuid import UUID, uuid4


@dataclass
class Empleado:
    """Empleado de una empresa auditora."""

    nombre: str
    apellido: str
    cargo: str
    email: str
    telefono: int
    id: UUID = field(default_factory=uuid4)
