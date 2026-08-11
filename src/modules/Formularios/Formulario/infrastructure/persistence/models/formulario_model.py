"""Modelo SQLAlchemy para la tabla formularios."""

from datetime import date

from sqlalchemy import Date, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from src.shared.database import Base


class FormularioModel(Base):
    __tablename__ = "formularios"

    id: Mapped[str] = mapped_column(primary_key=True)
    empresa_auditada_id: Mapped[str] = mapped_column(
        String, ForeignKey("empresas_auditadas.id"), nullable=False
    )
    empleado_auditor_id: Mapped[str] = mapped_column(
        String, ForeignKey("empleados.id"), nullable=False
    )
    tipo: Mapped[str] = mapped_column(String, nullable=False)
    anio: Mapped[int] = mapped_column(Integer, nullable=False)
    fecha_presentacion: Mapped[date | None] = mapped_column(Date, nullable=True)
