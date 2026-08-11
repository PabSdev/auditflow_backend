from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.modules.organization.domain.entities.empresa_auditada import (
    Area,
    Contacto,
    EmpresaAuditada,
)
from src.modules.organization.infrastructure.persistence.models.empresa_auditada_area_model import (
    EmpresaAuditadaAreaModel,
)
from src.modules.organization.infrastructure.persistence.models.empresa_auditada_contacto_model import (
    EmpresaAuditadaContactoModel,
)
from src.modules.organization.infrastructure.persistence.models.empresa_auditada_model import (
    EmpresaAuditadaModel,
)


def _to_model(entity: EmpresaAuditada) -> EmpresaAuditadaModel:
    model = EmpresaAuditadaModel(
        id=str(entity.id),
        cif=entity.cif,
        nombre=entity.nombre,
        direccion=entity.direccion,
        codigo_postal=entity.codigo_postal,
        poblacion=entity.poblacion,
        provincia=entity.provincia,
    )
    # ponytail: orden = posición en la lista, no se manda desde el cliente
    model.areas = [
        EmpresaAuditadaAreaModel(
            id=str(a.id),
            empresa_auditada_id=str(entity.id),
            orden=i,
            nombre=a.nombre,
        )
        for i, a in enumerate(entity.areas)
    ]
    model.contactos = [
        EmpresaAuditadaContactoModel(
            id=str(c.id),
            empresa_auditada_id=str(entity.id),
            orden=i,
            nombre=c.nombre,
            cargo=c.cargo,
            departamento=c.departamento,
            telefono=c.telefono,
            email=c.email,
        )
        for i, c in enumerate(entity.contactos)
    ]
    return model


def _to_entity(model: EmpresaAuditadaModel) -> EmpresaAuditada:
    return EmpresaAuditada(
        id=UUID(model.id),
        cif=model.cif,
        nombre=model.nombre,
        direccion=model.direccion,
        codigo_postal=model.codigo_postal,
        poblacion=model.poblacion,
        provincia=model.provincia,
        areas=[Area(id=UUID(a.id), orden=a.orden, nombre=a.nombre) for a in model.areas],
        contactos=[
            Contacto(
                id=UUID(c.id),
                orden=c.orden,
                nombre=c.nombre,
                cargo=c.cargo,
                departamento=c.departamento,
                telefono=c.telefono,
                email=c.email,
            )
            for c in model.contactos
        ],
    )


class SqlAlchemyEmpresaAuditadaRepository:
    def __init__(self, session: AsyncSession):
        self._session = session

    async def guardar(self, entity: EmpresaAuditada) -> EmpresaAuditada:
        self._session.add(_to_model(entity))
        return entity

    async def obtener_por_id(self, id: str) -> EmpresaAuditada | None:
        model = await self._session.get(EmpresaAuditadaModel, id)
        return _to_entity(model) if model else None

    async def obtener_todos(self) -> list[EmpresaAuditada]:
        result = await self._session.execute(select(EmpresaAuditadaModel))
        return [_to_entity(m) for m in result.scalars().unique().all()]

    async def editar(self, entity: EmpresaAuditada) -> EmpresaAuditada:
        await self._session.merge(_to_model(entity))
        return entity

    async def eliminar(self, id: str) -> None:
        model = await self._session.get(EmpresaAuditadaModel, id)
        if model:
            await self._session.delete(model)
