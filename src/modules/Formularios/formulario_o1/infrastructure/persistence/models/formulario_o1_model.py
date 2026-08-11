from sqlalchemy import Boolean, Float, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from src.shared.database import Base


class FormularioO1Model(Base):
    __tablename__ = "formularios_o1"

    id: Mapped[str] = mapped_column(primary_key=True)
    formulario_id: Mapped[str] = mapped_column(String)
    numero: Mapped[int] = mapped_column(Integer)
    tic: Mapped[bool] = mapped_column(Boolean)
    denominacion: Mapped[str] = mapped_column(String)
    volumen: Mapped[float] = mapped_column(Float)
