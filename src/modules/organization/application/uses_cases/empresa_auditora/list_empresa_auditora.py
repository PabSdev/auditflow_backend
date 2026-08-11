from src.modules.organization.domain.entities.empresa_auditora import EmpresaAuditora
from src.shared.uow import UnitOfWork


class ListEmpresaAuditora:
    def __init__(self, uow: UnitOfWork) -> None:
        self.uow = uow

    async def execute(self) -> list[EmpresaAuditora]:
        return await self.uow.empresas_auditoras.obtener_todos()
