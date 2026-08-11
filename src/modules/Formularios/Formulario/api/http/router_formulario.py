from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException

from modules.Formularios.Formulario.api.dto.formulario import (
    FormularioCreate,
    FormularioResponse,
    FormularioUpdate,
)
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
from src.shared.database import get_db
from src.shared.uow import UnitOfWork

router = APIRouter(prefix="/formularios", tags=["Formulario (Instancia del Informe)"])


async def get_uow(db=Depends(get_db)):
    yield UnitOfWork(db)


@router.get("/", response_model=list[FormularioResponse])
async def list_formularios(uow: UnitOfWork = Depends(get_uow)):
    return await ListFormulario(uow).execute()


@router.get("/{formulario_id}", response_model=FormularioResponse)
async def get_formulario(formulario_id: str, uow: UnitOfWork = Depends(get_uow)):
    formulario = await ObtenerIdFormulario(uow).execute(formulario_id)
    if not formulario:
        raise HTTPException(status_code=404, detail="Formulario no encontrado")
    return formulario


@router.post("/", response_model=FormularioResponse, status_code=201)
async def create_formulario(
    data: FormularioCreate, uow: UnitOfWork = Depends(get_uow)
):
    return await CreateFormulario(uow).create(data)


@router.put("/{formulario_id}", response_model=FormularioResponse)
async def update_formulario(
    formulario_id: UUID,
    data: FormularioUpdate,
    uow: UnitOfWork = Depends(get_uow),
):
    return await EditFormulario(uow).execute(formulario_id, data)


@router.delete("/{formulario_id}", status_code=204)
async def delete_formulario(
    formulario_id: str, uow: UnitOfWork = Depends(get_uow)
):
    await EliminateFormulario(uow).execute(formulario_id)
