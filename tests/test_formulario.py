import asyncio
from datetime import date
from uuid import uuid4

from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker

from modules.Formularios.Formulario.application.use_cases.create_formulario import (
    CreateFormulario,
)
from modules.Formularios.Formulario.application.use_cases.edit_formulario import (
    EditFormulario,
)
from modules.Formularios.Formulario.application.use_cases.eliminate_formulario import (
    EliminateFormulario,
)
from modules.Formularios.Formulario.application.use_cases.list_formulario import (
    ListFormulario,
)
from modules.Formularios.Formulario.application.use_cases.obtenerid_formulario import (
    ObtenerIdFormulario,
)
from src.modules.Formularios.Formulario.domain.entities.formulario import Formulario
from src.shared.database import Base
from src.shared.uow import UnitOfWork


class DummyFormularioDTO:
    def __init__(
        self,
        empresa_auditada_id,
        empleado_auditor_id,
        tipo,
        anio,
        fecha_presentacion=None,
    ):
        self.empresa_auditada_id = empresa_auditada_id
        self.empleado_auditor_id = empleado_auditor_id
        self.tipo = tipo
        self.anio = anio
        self.fecha_presentacion = fecha_presentacion


async def run_tests():
    print("--- 1. Testing Domain Entity ---")
    empresa_id = uuid4()
    auditor_id = uuid4()
    form = Formulario(
        empresa_auditada_id=empresa_id,
        empleado_auditor_id=auditor_id,
        tipo="0-1",
        anio=2026,
        fecha_presentacion=date(2026, 8, 10),
    )
    assert form.tipo == "0-1"
    assert form.anio == 2026
    assert form.fecha_presentacion == date(2026, 8, 10)
    print("✓ Domain Entity test passed.")

    print("\n--- 2. Testing Database Repository & Use Cases ---")
    engine = create_async_engine("sqlite+aiosqlite:///:memory:", echo=False)
    async_session = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async with async_session() as session:
        uow = UnitOfWork(session)

        # Create Use Case
        dto = DummyFormularioDTO(
            empresa_auditada_id=empresa_id,
            empleado_auditor_id=auditor_id,
            tipo="0-1",
            anio=2026,
            fecha_presentacion=date(2026, 8, 10),
        )
        created = await CreateFormulario(uow).create(dto)
        assert created.id is not None
        assert created.tipo == "0-1"

        # List Use Case
        all_forms = await ListFormulario(uow).execute()
        assert len(all_forms) == 1

        # Get By ID
        found = await ObtenerIdFormulario(uow).execute(str(created.id))
        assert found is not None
        assert found.id == created.id
        assert found.anio == 2026

        # Edit Use Case
        edit_dto = DummyFormularioDTO(
            empresa_auditada_id=empresa_id,
            empleado_auditor_id=auditor_id,
            tipo="0-2",
            anio=2027,
            fecha_presentacion=date(2027, 1, 15),
        )
        edited = await EditFormulario(uow).execute(created.id, edit_dto)
        assert edited.tipo == "0-2"
        assert edited.anio == 2027

        # Eliminate Use Case
        await EliminateFormulario(uow).execute(str(created.id))
        after_delete = await ListFormulario(uow).execute()
        assert len(after_delete) == 0

    await engine.dispose()
    print("✓ Repository & Use Cases tests passed.")


if __name__ == "__main__":
    asyncio.run(run_tests())
