from src.modules.organization.domain.entities.empresa_auditada import EmpresaAuditada
from src.shared.uow import UnitOfWork


class ObtenerIdEmpresaAuditada:
    def __init__(self, uow: UnitOfWork) -> None:
        self.uow = uow

    async def execute(self, empresa_id: str) -> EmpresaAuditada:
        search = await self.uow.empresas_auditadas.obtener_por_id(empresa_id)
        if not search:
            raise ValueError(f"Empresa con ID {empresa_id} no encontrada")
        return search
