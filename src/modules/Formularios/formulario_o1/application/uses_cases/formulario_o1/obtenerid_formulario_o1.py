from src.modules.Formularios.formulario_o1.domain.entities.formulario_o1 import (
    FormularioO1,
)
from src.shared.uow import UnitOfWork


class ObtenerIdFormularioO1:
    def __init__(self, uow: UnitOfWork) -> None:
        self.uow = uow

    async def execute(self, formulario_id: str) -> FormularioO1:
        search = await self.uow.formularios_o1.obtener_por_id(formulario_id)
        if not search:
            raise ValueError(f"Formulario O-1 con ID {formulario_id} no encontrado")
        return search
