from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.modules.Formularios.formulario_o1.domain.entities.formulario_o1 import (
    FormularioO1,
)
from src.modules.Formularios.formulario_o1.infrastructure.persistence.models.formulario_o1_model import (
    FormularioO1Model,
)


def _to_model(entity: FormularioO1) -> FormularioO1Model:
    return FormularioO1Model(
        id=str(entity.id),
        formulario_id=str(entity.formulario_id),
        numero=entity.numero,
        tic=entity.tic,
        denominacion=entity.denominacion,
        volumen=entity.volumen,
    )


def _to_entity(model: FormularioO1Model) -> FormularioO1:
    return FormularioO1(
        id=UUID(model.id),
        formulario_id=UUID(model.formulario_id),
        numero=model.numero,
        tic=model.tic,
        denominacion=model.denominacion,
        volumen=model.volumen,
    )


class SqlAlchemyFormularioO1Repository:
    def __init__(self, session: AsyncSession):
        self._session = session

    async def guardar(self, entity: FormularioO1) -> FormularioO1:
        self._session.add(_to_model(entity))
        return entity

    async def obtener_por_id(self, id: str) -> FormularioO1 | None:
        model = await self._session.get(FormularioO1Model, id)
        return _to_entity(model) if model else None

    async def obtener_todos(self) -> list[FormularioO1]:
        result = await self._session.execute(select(FormularioO1Model))
        return [_to_entity(m) for m in result.scalars().all()]

    async def editar(self, entity: FormularioO1) -> FormularioO1:
        await self._session.merge(_to_model(entity))
        return entity

    async def eliminar(self, id: str) -> None:
        model = await self._session.get(FormularioO1Model, id)
        if model:
            await self._session.delete(model)
