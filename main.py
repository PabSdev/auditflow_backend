from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from modules.Formularios.Formulario.api.http.router_formulario import (
    router as formularios_router,
)
from src.modules.Formularios.formulario_o1.infrastructure.api.http.router_formulario_o1 import (
    router as formularios_o1_router,
)
from src.modules.organization.api.http.router_empresas_auditadas import (
    router as auditadas_router,
)
from src.modules.organization.api.http.router_empresas_auditoras import (
    router as auditoras_router,
)
from src.shared.database import engine


@asynccontextmanager
async def lifespan(app: FastAPI):
    yield
    await engine.dispose()


app = FastAPI(
    title="AuditFlow API",
    description="API para la gestión de auditorías y formularios O-1, O-2 y O-3",
    version="0.1.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:8000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auditoras_router)
app.include_router(auditadas_router)
app.include_router(formularios_router)
app.include_router(formularios_o1_router)
