from src.modules.organization.domain.entities.empresa_auditora import EmpresaAuditora
from src.shared.uow import UnitOfWork


class CreateEmpresaAuditora:
    def __init__(self, uow: UnitOfWork) -> None:
        self.uow = uow

    async def create(self, datos_empresa) -> EmpresaAuditora:
        empresa_auditora_nueva = EmpresaAuditora(
            cif=datos_empresa.cif,
            nombre=datos_empresa.nombre,
            razon_social=datos_empresa.razon_social,
            cnae=datos_empresa.cnae,
            direccion=datos_empresa.direccion,
            codigo_postal=datos_empresa.codigo_postal,
        )
        await self.uow.empresas_auditoras.guardar(empresa_auditora_nueva)
        await self.uow.commit()
        return empresa_auditora_nueva
