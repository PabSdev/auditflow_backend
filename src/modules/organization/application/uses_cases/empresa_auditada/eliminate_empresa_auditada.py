from src.shared.uow import UnitOfWork


class EliminateEmpresaAuditada:
    def __init__(self, uow: UnitOfWork) -> None:
        self.uow = uow

    async def execute(self, empresa_id: str) -> None:
        await self.uow.empresas_auditadas.eliminar(empresa_id)
        await self.uow.commit()
