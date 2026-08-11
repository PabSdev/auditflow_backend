from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from src.shared.database import Base


class EmpresaAuditoraModel(Base):
    __tablename__ = "empresas_auditoras"

    id: Mapped[str] = mapped_column(primary_key=True)
    cif: Mapped[str] = mapped_column(String)
    nombre: Mapped[str] = mapped_column(String)
    razon_social: Mapped[str] = mapped_column(String)
    cnae: Mapped[str] = mapped_column(String)
    direccion: Mapped[str] = mapped_column(String)
    codigo_postal: Mapped[int] = mapped_column(Integer)
