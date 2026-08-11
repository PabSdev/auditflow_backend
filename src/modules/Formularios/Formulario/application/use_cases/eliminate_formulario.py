from src.shared.uow import UnitOfWork


class EliminateFormulario:
    def __init__(self, uow: UnitOfWork) -> None:
        self.uow = uow

    async def execute(self, id: str) -> None:
        await self.uow.formularios.eliminar(id)
        await self.uow.commit()
