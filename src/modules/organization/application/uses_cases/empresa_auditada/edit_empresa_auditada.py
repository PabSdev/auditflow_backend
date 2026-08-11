from uuid import UUID

from src.modules.organization.domain.entities.empresa_auditada import (
    Area,
    Contacto,
    EmpresaAuditada,
)
from src.shared.uow import UnitOfWork


class EditEmpresaAuditada:
    def __init__(self, uow: UnitOfWork) -> None:
        self.uow = uow

    async def execute(self, empresa_id: UUID, datos_empresa) -> EmpresaAuditada:
        empresa_editada = EmpresaAuditada(
            id=empresa_id,
            cif=datos_empresa.cif,
            nombre=datos_empresa.nombre,
            direccion=datos_empresa.direccion,
            codigo_postal=datos_empresa.codigo_postal,
            poblacion=datos_empresa.poblacion,
            provincia=datos_empresa.provincia,
            areas=[Area(nombre=a.nombre) for a in datos_empresa.areas],
            contactos=[
                Contacto(
                    nombre=c.nombre,
                    cargo=c.cargo,
                    departamento=c.departamento,
                    telefono=c.telefono,
                    email=c.email,
                )
                for c in datos_empresa.contactos
            ],
        )
        await self.uow.empresas_auditadas.editar(empresa_editada)
        await self.uow.commit()
        return empresa_editada
