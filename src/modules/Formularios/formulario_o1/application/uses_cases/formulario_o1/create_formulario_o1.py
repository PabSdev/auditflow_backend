from src.modules.Formularios.formulario_o1.domain.entities.formulario_o1 import (
    FormularioO1,
)
from src.shared.uow import UnitOfWork


class CreateFormularioO1:
    def __init__(self, uow: UnitOfWork) -> None:
        self.uow = uow

    async def create(self, datos) -> FormularioO1:
        formulario_nuevo = FormularioO1(
            numero=datos.numero,
            tic=datos.tic,
            denominacion=datos.denominacion,
            volumen=datos.volumen,
            formulario_id=datos.formulario_id,
        )
        await self.uow.formularios_o1.guardar(formulario_nuevo)
        await self.uow.commit()
        return formulario_nuevo
