from src.modules.organization.domain.entities.empleado import Empleado
from src.shared.uow import UnitOfWork


class CreateEmpleado:
    def __init__(self, uow: UnitOfWork) -> None:
        self.uow = uow

    async def create(self, datos_empleado) -> Empleado:
        empleado_nuevo = Empleado(
            nombre=datos_empleado.nombre,
            apellido=datos_empleado.apellido,
            cargo=datos_empleado.cargo,
            email=datos_empleado.email,
            telefono=datos_empleado.telefono,
        )
        await self.uow.empleados.guardar(empleado_nuevo)
        await self.uow.commit()
        return empleado_nuevo
