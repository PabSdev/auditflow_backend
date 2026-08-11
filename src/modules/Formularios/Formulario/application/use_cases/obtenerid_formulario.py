from src.modules.Formularios.Formulario.domain.entities.formulario import (
    Formulario,
)
from src.shared.uow import UnitOfWork


class ObtenerIdFormulario:
    def __init__(self, uow: UnitOfWork) -> None:
        self.uow = uow

    async def execute(self, id: str) -> Formulario | None:
        return await self.uow.formularios.obtener_por_id(id)
