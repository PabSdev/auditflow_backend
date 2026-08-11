from sqlalchemy import ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from src.shared.database import Base


class EmpresaAuditadaContactoModel(Base):
    __tablename__ = "empresa_auditada_contactos"

    id: Mapped[str] = mapped_column(primary_key=True)
    empresa_auditada_id: Mapped[str] = mapped_column(ForeignKey("empresas_auditadas.id"))
    orden: Mapped[int] = mapped_column(Integer)
    nombre: Mapped[str] = mapped_column(String)
    cargo: Mapped[str] = mapped_column(String)
    departamento: Mapped[str] = mapped_column(String)
    telefono: Mapped[str] = mapped_column(String)
    email: Mapped[str] = mapped_column(String)
