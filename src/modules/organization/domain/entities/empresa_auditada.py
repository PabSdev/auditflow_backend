"""Entidad EmpresaAuditada."""

from dataclasses import dataclass, field
from uuid import UUID, uuid4


@dataclass
class Area:
    """Área afectada de una empresa auditada."""

    nombre: str
    orden: int = 0
    id: UUID = field(default_factory=uuid4)


@dataclass
class Contacto:
    """Persona de contacto de una empresa auditada."""

    nombre: str
    cargo: str
    departamento: str
    telefono: str
    email: str
    orden: int = 0
    id: UUID = field(default_factory=uuid4)


@dataclass
class EmpresaAuditada:
    """Empresa que recibe el servicio de auditoría."""

    cif: str
    nombre: str
    direccion: str
    codigo_postal: int
    poblacion: str
    provincia: str
    areas: list[Area] = field(default_factory=list)
    contactos: list[Contacto] = field(default_factory=list)
    id: UUID = field(default_factory=uuid4)
