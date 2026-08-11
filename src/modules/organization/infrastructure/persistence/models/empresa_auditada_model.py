from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.modules.organization.infrastructure.persistence.models.empresa_auditada_area_model import (
    EmpresaAuditadaAreaModel,
)
from src.modules.organization.infrastructure.persistence.models.empresa_auditada_contacto_model import (
    EmpresaAuditadaContactoModel,
)
from src.shared.database import Base


class EmpresaAuditadaModel(Base):
    __tablename__ = "empresas_auditadas"

    id: Mapped[str] = mapped_column(primary_key=True)
    cif: Mapped[str] = mapped_column(String)
    nombre: Mapped[str] = mapped_column(String)
    direccion: Mapped[str] = mapped_column(String)
    codigo_postal: Mapped[int] = mapped_column(Integer)
    poblacion: Mapped[str] = mapped_column(String)
    provincia: Mapped[str] = mapped_column(String)

    # ponytail: selectin evita lazy-load async (MissingGreenlet); delete-orphan
    # hace que editar la empresa reemplace áreas/contactos sin código extra
    areas: Mapped[list[EmpresaAuditadaAreaModel]] = relationship(
        cascade="all, delete-orphan",
        order_by="EmpresaAuditadaAreaModel.orden",
        lazy="selectin",
    )
    contactos: Mapped[list[EmpresaAuditadaContactoModel]] = relationship(
        cascade="all, delete-orphan",
        order_by="EmpresaAuditadaContactoModel.orden",
        lazy="selectin",
    )
