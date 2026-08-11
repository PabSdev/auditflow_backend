from src.shared.uow import UnitOfWork


class EliminateFormularioO1:
    def __init__(self, uow: UnitOfWork) -> None:
        self.uow = uow

    async def execute(self, formulario_id: str) -> None:
        await self.uow.formularios_o1.eliminar(formulario_id)
        await self.uow.commit()
