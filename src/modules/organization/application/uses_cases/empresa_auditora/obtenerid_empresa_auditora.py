from src.modules.organization.domain.entities.empresa_auditora import EmpresaAuditora
from src.shared.uow import UnitOfWork


class ObtenerIdEmpresaAuditora:
    def __init__(self, uow: UnitOfWork) -> None:
        self.uow = uow

    async def execute(self, empresa_id: str) -> EmpresaAuditora:
        search = await self.uow.empresas_auditoras.obtener_por_id(empresa_id)
        if not search:
            raise ValueError(f"Empresa con ID {empresa_id} no encontrada")
        return search
