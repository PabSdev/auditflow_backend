from uuid import UUID

from src.modules.organization.domain.entities.empresa_auditora import EmpresaAuditora
from src.shared.uow import UnitOfWork


class EditEmpresaAuditora:
    def __init__(self, uow: UnitOfWork) -> None:
        self.uow = uow

    async def execute(self, empresa_id: UUID, datos_empresa) -> EmpresaAuditora:
        empresa_editada = EmpresaAuditora(
            id=empresa_id,
            cif=datos_empresa.cif,
            nombre=datos_empresa.nombre,
            razon_social=datos_empresa.razon_social,
            cnae=datos_empresa.cnae,
            direccion=datos_empresa.direccion,
            codigo_postal=datos_empresa.codigo_postal,
        )
        await self.uow.empresas_auditoras.editar(empresa_editada)
        await self.uow.commit()
        return empresa_editada
