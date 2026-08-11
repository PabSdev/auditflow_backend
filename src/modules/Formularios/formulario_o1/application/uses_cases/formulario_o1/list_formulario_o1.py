from src.modules.Formularios.formulario_o1.domain.entities.formulario_o1 import (
    FormularioO1,
)
from src.shared.uow import UnitOfWork


class ListFormularioO1:
    def __init__(self, uow: UnitOfWork) -> None:
        self.uow = uow

    async def execute(self) -> list[FormularioO1]:
        return await self.uow.formularios_o1.obtener_todos()
