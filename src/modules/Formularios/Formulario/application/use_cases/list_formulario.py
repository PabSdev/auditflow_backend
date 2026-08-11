from src.modules.Formularios.Formulario.domain.entities.formulario import Formulario
from src.shared.uow import UnitOfWork


class ListFormulario:
    def __init__(self, uow: UnitOfWork) -> None:
        self.uow = uow

    async def execute(self) -> list[Formulario]:
        return await self.uow.formularios.obtener_todos()
