from uuid import UUID

from src.modules.organization.domain.entities.empleado import Empleado
from src.shared.uow import UnitOfWork


class EditEmpleado:
    def __init__(self, uow: UnitOfWork) -> None:
        self.uow = uow

    async def execute(self, empleado_id: UUID, datos_empleado) -> Empleado:
        empleado_editado = Empleado(
            id=empleado_id,
            nombre=datos_empleado.nombre,
            apellido=datos_empleado.apellido,
            cargo=datos_empleado.cargo,
            email=datos_empleado.email,
            telefono=datos_empleado.telefono,
        )
        await self.uow.empleados.editar(empleado_editado)
        await self.uow.commit()
        return empleado_editado
