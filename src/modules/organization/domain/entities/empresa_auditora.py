"""Entidad EmpresaAuditora."""

from dataclasses import dataclass, field
from uuid import UUID, uuid4


@dataclass
class EmpresaAuditora:
    """Empresa auditora (firma de auditoría)."""

    cif: str
    nombre: str
    razon_social: str
    cnae: str
    direccion: str
    codigo_postal: int
    id: UUID = field(default_factory=uuid4)
