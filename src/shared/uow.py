from sqlalchemy.ext.asyncio import AsyncSession

from src.modules.Formularios.Formulario.infrastructure.repositories.formulario_repository import (
    SqlAlchemyFormularioRepository,
)
from src.modules.Formularios.formulario_o1.infrastructure.repositories.formulario_o1_repository import (
    SqlAlchemyFormularioO1Repository,
)
from src.modules.organization.infrastructure.repositories.empleado_repository import (
    SqlAlchemyEmpleadoRepository,
)
from src.modules.organization.infrastructure.repositories.empresa_auditada_repository import (
    SqlAlchemyEmpresaAuditadaRepository,
)
from src.modules.organization.infrastructure.repositories.empresa_auditora_repository import (
    SqlAlchemyEmpresaAuditoraRepository,
)


class UnitOfWork:
    def __init__(self, session: AsyncSession):
        self._session = session
        self.empresas_auditoras = SqlAlchemyEmpresaAuditoraRepository(session)
        self.empresas_auditadas = SqlAlchemyEmpresaAuditadaRepository(session)
        self.empleados = SqlAlchemyEmpleadoRepository(session)
        self.formularios = SqlAlchemyFormularioRepository(session)
        self.formularios_o1 = SqlAlchemyFormularioO1Repository(session)

    async def commit(self):
        await self._session.commit()

    async def rollback(self):
        await self._session.rollback()
