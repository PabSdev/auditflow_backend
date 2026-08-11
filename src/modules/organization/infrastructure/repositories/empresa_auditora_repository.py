from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.modules.organization.domain.entities.empresa_auditora import EmpresaAuditora
from src.modules.organization.infrastructure.persistence.models.empresa_auditora_model import (
    EmpresaAuditoraModel,
)


def _to_model(entity: EmpresaAuditora) -> EmpresaAuditoraModel:
    return EmpresaAuditoraModel(
        id=str(entity.id),
        cif=entity.cif,
        nombre=entity.nombre,
        razon_social=entity.razon_social,
        cnae=entity.cnae,
        direccion=entity.direccion,
        codigo_postal=entity.codigo_postal,
    )


def _to_entity(model: EmpresaAuditoraModel) -> EmpresaAuditora:
    return EmpresaAuditora(
        id=UUID(model.id),
        cif=model.cif,
        nombre=model.nombre,
        razon_social=model.razon_social,
        cnae=model.cnae,
        direccion=model.direccion,
        codigo_postal=model.codigo_postal,
    )


class SqlAlchemyEmpresaAuditoraRepository:
    def __init__(self, session: AsyncSession):
        self._session = session

    async def guardar(self, entity: EmpresaAuditora) -> EmpresaAuditora:
        self._session.add(_to_model(entity))
        return entity

    async def obtener_por_id(self, id: str) -> EmpresaAuditora | None:
        model = await self._session.get(EmpresaAuditoraModel, id)
        return _to_entity(model) if model else None

    async def obtener_todos(self) -> list[EmpresaAuditora]:
        result = await self._session.execute(select(EmpresaAuditoraModel))
        return [_to_entity(m) for m in result.scalars().all()]

    async def editar(self, entity: EmpresaAuditora) -> EmpresaAuditora:
        await self._session.merge(_to_model(entity))
        return entity

    async def eliminar(self, id: str) -> None:
        model = await self._session.get(EmpresaAuditoraModel, id)
        if model:
            await self._session.delete(model)
