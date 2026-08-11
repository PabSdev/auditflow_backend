from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException

from src.modules.Formularios.formulario_o1.application.uses_cases.formulario_o1.create_formulario_o1 import (
    CreateFormularioO1,
)
from src.modules.Formularios.formulario_o1.application.uses_cases.formulario_o1.edit_formulario_o1 import (
    EditFormularioO1,
)
from src.modules.Formularios.formulario_o1.application.uses_cases.formulario_o1.eliminate_formulario_o1 import (
    EliminateFormularioO1,
)
from src.modules.Formularios.formulario_o1.application.uses_cases.formulario_o1.list_formulario_o1 import (
    ListFormularioO1,
)
from src.modules.Formularios.formulario_o1.application.uses_cases.formulario_o1.obtenerid_formulario_o1 import (
    ObtenerIdFormularioO1,
)
from src.modules.Formularios.formulario_o1.infrastructure.api.dto.formulario_o1 import (
    FormularioO1Create,
    FormularioO1Response,
    FormularioO1Update,
)
from src.shared.database import get_db
from src.shared.uow import UnitOfWork

router = APIRouter(prefix="/formularios-o1", tags=["Formulario O-1"])


async def get_uow(db=Depends(get_db)):
    yield UnitOfWork(db)


@router.get("/", response_model=list[FormularioO1Response])
async def list_formularios_o1(uow: UnitOfWork = Depends(get_uow)):
    return await ListFormularioO1(uow).execute()


@router.get("/{formulario_id}", response_model=FormularioO1Response)
async def get_formulario_o1(formulario_id: str, uow: UnitOfWork = Depends(get_uow)):
    try:
        return await ObtenerIdFormularioO1(uow).execute(formulario_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e)) from e


@router.post("/", response_model=FormularioO1Response, status_code=201)
async def create_formulario_o1(
    data: FormularioO1Create, uow: UnitOfWork = Depends(get_uow)
):
    return await CreateFormularioO1(uow).create(data)


@router.put("/{formulario_id}", response_model=FormularioO1Response)
async def update_formulario_o1(
    formulario_id: UUID,
    data: FormularioO1Update,
    uow: UnitOfWork = Depends(get_uow),
):
    return await EditFormularioO1(uow).execute(formulario_id, data)


@router.delete("/{formulario_id}", status_code=204)
async def delete_formulario_o1(
    formulario_id: str, uow: UnitOfWork = Depends(get_uow)
):
    await EliminateFormularioO1(uow).execute(formulario_id)
