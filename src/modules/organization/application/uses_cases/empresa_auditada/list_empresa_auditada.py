from src.modules.organization.domain.entities.empresa_auditada import EmpresaAuditada
from src.shared.uow import UnitOfWork


class ListEmpresaAuditada:
    def __init__(self, uow: UnitOfWork) -> None:
        self.uow = uow

    async def execute(self) -> list[EmpresaAuditada]:
        return await self.uow.empresas_auditadas.obtener_todos()
