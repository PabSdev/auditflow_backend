from uuid import UUID

from fastapi import APIRouter, Depends

from src.modules.organization.api.dto.empresa_auditada import (
    EmpresaAuditadaCreate,
    EmpresaAuditadaResponse,
)
from src.modules.organization.application.uses_cases.empresa_auditada.create_empresa_auditada import (
    CreateEmpresaAuditada,
)
from src.modules.organization.application.uses_cases.empresa_auditada.edit_empresa_auditada import (
    EditEmpresaAuditada,
)
from src.modules.organization.application.uses_cases.empresa_auditada.eliminate_empresa_auditada import (
    EliminateEmpresaAuditada,
)
from src.modules.organization.application.uses_cases.empresa_auditada.list_empresa_auditada import (
    ListEmpresaAuditada,
)
from src.modules.organization.application.uses_cases.empresa_auditada.obtenerid_empresa_auditada import (
    ObtenerIdEmpresaAuditada,
)
from src.shared.database import get_db
from src.shared.uow import UnitOfWork

router = APIRouter(prefix="/empresas-auditadas", tags=["Empresas Auditadas"])


async def get_uow(db=Depends(get_db)):
    yield UnitOfWork(db)


@router.get("/", response_model=list[EmpresaAuditadaResponse])
async def list_empresas_auditadas(uow: UnitOfWork = Depends(get_uow)):
    return await ListEmpresaAuditada(uow).execute()


@router.get("/{empresa_id}", response_model=EmpresaAuditadaResponse)
async def get_empresa_auditada(empresa_id: str, uow: UnitOfWork = Depends(get_uow)):
    return await ObtenerIdEmpresaAuditada(uow).execute(empresa_id)


@router.post("/", response_model=EmpresaAuditadaResponse, status_code=201)
async def create_empresa_auditada(
    data: EmpresaAuditadaCreate, uow: UnitOfWork = Depends(get_uow)
):
    return await CreateEmpresaAuditada(uow).create(data)


@router.put("/{empresa_id}", response_model=EmpresaAuditadaResponse)
async def update_empresa_auditada(
    empresa_id: UUID, data: EmpresaAuditadaCreate, uow: UnitOfWork = Depends(get_uow)
):
    return await EditEmpresaAuditada(uow).execute(empresa_id, data)


@router.delete("/{empresa_id}", status_code=204)
async def delete_empresa_auditada(
    empresa_id: str, uow: UnitOfWork = Depends(get_uow)
):
    await EliminateEmpresaAuditada(uow).execute(empresa_id)
