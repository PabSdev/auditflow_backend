from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from src.shared.database import Base


class EmpleadoModel(Base):
    __tablename__ = "empleados"

    id: Mapped[str] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String)
    apellido: Mapped[str] = mapped_column(String)
    cargo: Mapped[str] = mapped_column(String)
    email: Mapped[str] = mapped_column(String)
    telefono: Mapped[int] = mapped_column(Integer)
