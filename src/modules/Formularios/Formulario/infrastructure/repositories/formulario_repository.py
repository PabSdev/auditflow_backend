from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.modules.Formularios.Formulario.domain.entities.formulario import Formulario
from src.modules.Formularios.Formulario.infrastructure.persistence.models.formulario_model import (
    FormularioModel,
)


def _to_model(entity: Formulario) -> FormularioModel:
    return FormularioModel(
        id=str(entity.id),
        empresa_auditada_id=str(entity.empresa_auditada_id),
        empleado_auditor_id=str(entity.empleado_auditor_id),
        tipo=entity.tipo,
        anio=entity.anio,
        fecha_presentacion=entity.fecha_presentacion,
    )


def _to_entity(model: FormularioModel) -> Formulario:
    return Formulario(
        id=UUID(model.id),
        empresa_auditada_id=UUID(model.empresa_auditada_id),
        empleado_auditor_id=UUID(model.empleado_auditor_id),
        tipo=model.tipo,
        anio=model.anio,
        fecha_presentacion=model.fecha_presentacion,
    )


class SqlAlchemyFormularioRepository:
    def __init__(self, session: AsyncSession):
        self._session = session

    async def guardar(self, entity: Formulario) -> Formulario:
        self._session.add(_to_model(entity))
        return entity

    async def obtener_por_id(self, id: str) -> Formulario | None:
        model = await self._session.get(FormularioModel, id)
        return _to_entity(model) if model else None

    async def obtener_todos(self) -> list[Formulario]:
        result = await self._session.execute(select(FormularioModel))
        return [_to_entity(m) for m in result.scalars().all()]

    async def editar(self, entity: Formulario) -> Formulario:
        await self._session.merge(_to_model(entity))
        return entity

    async def eliminar(self, id: str) -> None:
        model = await self._session.get(FormularioModel, id)
        if model:
            await self._session.delete(model)
