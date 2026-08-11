from uuid import UUID

from src.modules.Formularios.formulario_o1.domain.entities.formulario_o1 import (
    FormularioO1,
)
from src.shared.uow import UnitOfWork


class EditFormularioO1:
    def __init__(self, uow: UnitOfWork) -> None:
        self.uow = uow

    async def execute(self, formulario_id: UUID, datos) -> FormularioO1:
        formulario_editado = FormularioO1(
            id=formulario_id,
            numero=datos.numero,
            tic=datos.tic,
            denominacion=datos.denominacion,
            volumen=datos.volumen,
            formulario_id=datos.formulario_id,
        )
        await self.uow.formularios_o1.editar(formulario_editado)
        await self.uow.commit()
        return formulario_editado
