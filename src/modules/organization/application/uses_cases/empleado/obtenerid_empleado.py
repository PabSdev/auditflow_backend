from src.modules.organization.domain.entities.empleado import Empleado
from src.shared.uow import UnitOfWork


class ObtenerIdEmpleado:
    def __init__(self, uow: UnitOfWork) -> None:
        self.uow = uow

    async def execute(self, empleado_id: str) -> Empleado:
        search = await self.uow.empleados.obtener_por_id(empleado_id)
        if not search:
            raise ValueError(f"Empleado con ID {empleado_id} no encontrado")
        return search
