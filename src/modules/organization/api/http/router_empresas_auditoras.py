from uuid import UUID

from fastapi import APIRouter, Depends

from src.modules.organization.api.dto.empresa_auditora import (
    EmpresaAuditoraCreate,
    EmpresaAuditoraResponse,
    EmpresaAuditoraUpdate,
)
from src.modules.organization.application.uses_cases.empresa_auditora.create_empresa_auditora import (
    CreateEmpresaAuditora,
)
from src.modules.organization.application.uses_cases.empresa_auditora.edit_empresa_auditora import (
    EditEmpresaAuditora,
)
from src.modules.organization.application.uses_cases.empresa_auditora.eliminate_empresa_auditoria import (
    EliminateEmpresaAuditora,
)
from src.modules.organization.application.uses_cases.empresa_auditora.list_empresa_auditora import (
    ListEmpresaAuditora,
)
from src.modules.organization.application.uses_cases.empresa_auditora.obtenerid_empresa_auditora import (
    ObtenerIdEmpresaAuditora,
)
from src.shared.database import get_db
from src.shared.uow import UnitOfWork

router = APIRouter(prefix="/empresas-auditoras", tags=["Empresas Auditoras"])


async def get_uow(db=Depends(get_db)):
    yield UnitOfWork(db)


@router.get("/", response_model=list[EmpresaAuditoraResponse])
async def list_empresas_auditoras(uow: UnitOfWork = Depends(get_uow)):
    return await ListEmpresaAuditora(uow).execute()


@router.get("/{empresa_id}", response_model=EmpresaAuditoraResponse)
async def get_empresa_auditora(empresa_id: str, uow: UnitOfWork = Depends(get_uow)):
    return await ObtenerIdEmpresaAuditora(uow).execute(empresa_id)


@router.post("/", response_model=EmpresaAuditoraResponse, status_code=201)
async def create_empresa_auditora(
    data: EmpresaAuditoraCreate, uow: UnitOfWork = Depends(get_uow)
):
    return await CreateEmpresaAuditora(uow).create(data)


@router.put("/{empresa_id}", response_model=EmpresaAuditoraResponse)
async def update_empresa_auditora(
    empresa_id: UUID,
    data: EmpresaAuditoraUpdate,
    uow: UnitOfWork = Depends(get_uow),
):
    return await EditEmpresaAuditora(uow).execute(empresa_id, data)


@router.delete("/{empresa_id}", status_code=204)
async def delete_empresa_auditora(
    empresa_id: str, uow: UnitOfWork = Depends(get_uow)
):
    await EliminateEmpresaAuditora(uow).execute(empresa_id)
