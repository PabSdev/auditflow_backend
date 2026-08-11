from uuid import UUID

from src.modules.Formularios.Formulario.domain.entities.formulario import Formulario
from src.shared.uow import UnitOfWork


class EditFormulario:
    def __init__(self, uow: UnitOfWork) -> None:
        self.uow = uow

    async def execute(self, id: UUID, datos) -> Formulario:
        formulario = Formulario(
            id=id,
            empresa_auditada_id=datos.empresa_auditada_id,
            empleado_auditor_id=datos.empleado_auditor_id,
            tipo=datos.tipo,
            anio=datos.anio,
            fecha_presentacion=datos.fecha_presentacion,
        )
        editado = await self.uow.formularios.editar(formulario)
        await self.uow.commit()
        return editado
