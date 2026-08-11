from src.shared.uow import UnitOfWork


class EliminateEmpleado:
    def __init__(self, uow: UnitOfWork) -> None:
        self.uow = uow

    async def execute(self, empleado_id: str) -> None:
        await self.uow.empleados.eliminar(empleado_id)
        await self.uow.commit()
