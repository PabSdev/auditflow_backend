from src.modules.organization.domain.entities.empleado import Empleado
from src.shared.uow import UnitOfWork


class ListEmpleado:
    def __init__(self, uow: UnitOfWork) -> None:
        self.uow = uow

    async def execute(self) -> list[Empleado]:
        return await self.uow.empleados.obtener_todos()
