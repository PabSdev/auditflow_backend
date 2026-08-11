from src.shared.uow import UnitOfWork


class EliminateEmpresaAuditora:
    def __init__(self, uow: UnitOfWork) -> None:
        self.uow = uow

    async def execute(self, empresa_id: str) -> None:
        await self.uow.empresas_auditoras.eliminar(empresa_id)
        await self.uow.commit()
