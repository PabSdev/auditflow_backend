from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.modules.organization.domain.entities.empleado import Empleado
from src.modules.organization.infrastructure.persistence.models.empleado_model import (
    EmpleadoModel,
)


def _to_model(entity: Empleado) -> EmpleadoModel:
    return EmpleadoModel(
        id=str(entity.id),
        nombre=entity.nombre,
        apellido=entity.apellido,
        cargo=entity.cargo,
        email=entity.email,
        telefono=entity.telefono,
    )


def _to_entity(model: EmpleadoModel) -> Empleado:
    return Empleado(
        id=UUID(model.id),
        nombre=model.nombre,
        apellido=model.apellido,
        cargo=model.cargo,
        email=model.email,
        telefono=model.telefono,
    )


class SqlAlchemyEmpleadoRepository:
    def __init__(self, session: AsyncSession):
        self._session = session

    async def guardar(self, entity: Empleado) -> Empleado:
        self._session.add(_to_model(entity))
        return entity

    async def obtener_por_id(self, id: str) -> Empleado | None:
        model = await self._session.get(EmpleadoModel, id)
        return _to_entity(model) if model else None

    async def obtener_todos(self) -> list[Empleado]:
        result = await self._session.execute(select(EmpleadoModel))
        return [_to_entity(m) for m in result.scalars().all()]

    async def editar(self, entity: Empleado) -> Empleado:
        await self._session.merge(_to_model(entity))
        return entity

    async def eliminar(self, id: str) -> None:
        model = await self._session.get(EmpleadoModel, id)
        if model:
            await self._session.delete(model)
