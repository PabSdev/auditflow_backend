from src.modules.Formularios.Formulario.domain.entities.formulario import Formulario
from src.shared.uow import UnitOfWork


class CreateFormulario:
    def __init__(self, uow: UnitOfWork) -> None:
        self.uow = uow

    async def create(self, datos) -> Formulario:
        formulario_nuevo = Formulario(
            empresa_auditada_id=datos.empresa_auditada_id,
            empleado_auditor_id=datos.empleado_auditor_id,
            tipo=datos.tipo,
            anio=datos.anio,
            fecha_presentacion=datos.fecha_presentacion,
        )
        await self.uow.formularios.guardar(formulario_nuevo)
        await self.uow.commit()
        return formulario_nuevo
