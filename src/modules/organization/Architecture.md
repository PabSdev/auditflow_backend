# Módulo Organization

Gestiona las entidades del dominio organizacional: empresas auditoras, empresas auditadas y empleados. Implementa arquitectura DDD con patrón Unit of Work para coordinación transaccional.

## Estructura

```
organization/
├── domain/
│   ├── entities/                  # Entidades de dominio (dataclasses, UUID)
│   │   ├── empresa_auditora.py
│   │   ├── empresa_auditada.py
│   │   └── empleado.py
│   └── repository/                # Protocols (interfaces) de repositorio
│       ├── empresa_auditora_repository.py
│       ├── empresa_auditada_repository.py
│       └── empleado_repository.py
├── application/
│   └── uses_cases/                # Casos de uso (orquestan la lógica de negocio)
│       ├── empresa_auditora/      # CRUD: create, edit, eliminate, list, obtenerid
│       ├── empresa_auditada/      # CRUD: create, edit, eliminate, list, obtenerid
│       └── empleado/              # CRUD: create, edit, eliminate, list, obtenerid
└── infrastructure/
    ├── persistence/models/        # Modelos SQLAlchemy (ORM)
    │   ├── empresa_auditora_model.py
    │   ├── empresa_auditada_model.py        # + relationships areas/contactos (cascade delete-orphan)
    │   ├── empresa_auditada_area_model.py
    │   ├── empresa_auditada_contacto_model.py
    │   └── empleado_model.py
    └── repositories/              # Implementaciones concretas de los repositorios
        ├── empresa_auditora_repository.py
        ├── empresa_auditada_repository.py
        └── empleado_repository.py
```

## Arquitectura

El módulo sigue **Domain-Driven Design (DDD)** con tres capas:

| Capa | Responsabilidad | Depende de |
|---|---|---|
| `domain` | Entidades, reglas de negocio, protocols de repositorio | Nada |
| `application` | Casos de uso, orquestación | `domain` + `shared.uow` |
| `infrastructure` | Persistencia SQLAlchemy, repositorios concretos | `domain` + `shared.database` |

La capa `domain` no conoce SQLAlchemy. La capa `application` solo ve el `UnitOfWork` (sin SQL). La capa `infrastructure` implementa los protocols definidos en `domain`.

## Diagrama de capas y flujo de dependencias

```mermaid
graph TD
    subgraph shared
        DB[("database.py<br/>Base + SessionLocal<br/>+ get_db")]
        UOW["uow.py<br/>UnitOfWork"]
    end

    subgraph domain
        E[entities/*.py<br/>EmpresaAuditora<br/>EmpresaAuditada<br/>Empleado]
        RP[repository/*.py<br/>Protocols]
    end

    subgraph application
        UC[uses_cases/*.py<br/>Create/Edit/List/Eliminate/ObtenerId]
    end

    subgraph infrastructure
        M[persistence/models/*.py<br/>Modelos SQLAlchemy]
        IR[repositories/*.py<br/>SqlAlchemy*Repository]
    end

    M --> DB
    IR --> M
    IR --> E
    IR --> RP
    UOW --> IR
    UC --> UOW
    UC --> E

    RP -.->|cumplido por| IR
```

## Flujo de una petición HTTP

```mermaid
sequenceDiagram
    participant Client
    participant FastAPI
    participant Depends as get_uow()
    participant UC as Use Case
    participant UOW as UnitOfWork
    participant Repo as SqlAlchemy*Repository
    participant DB as PostgreSQL

    Client->>FastAPI: POST /empresas-auditoras
    FastAPI->>Depends: get_uow()
    Depends->>Depends: get_db() → Session
    Depends->>UOW: UnitOfWork(session)
    Depends-->>FastAPI: uow

    FastAPI->>UC: CreateEmpresaAuditora(uow)
    UC->>UC: EmpresaAuditora(datos) → entity
    UC->>UOW: uow.empresas_auditoras.guardar(entity)
    UOW->>Repo: guardar(entity)
    Repo->>Repo: _to_model(entity) → model
    Repo->>DB: session.add(model)
    Repo-->>UOW: entity
    UOW-->>UC: entity
    UC->>UOW: uow.commit()
    UOW->>DB: session.commit()

    FastAPI->>Depends: finally: db.close()
    FastAPI-->>Client: 201 Created
```

## Mapeo Entidad ↔ Modelo

Cada repositorio concreto contiene dos funciones de mapeo que convierten entre la entidad de dominio y el modelo de persistencia:

```mermaid
graph LR
    subgraph "Domain (puro, sin ORM)"
        EA[EmpresaAuditora<br/>id: UUID<br/>codigo_postal: int]
    end

    subgraph "Infrastructure (ORM)"
        EAM[EmpresaAuditoraModel<br/>id: str<br/>codigo_postal: int]
    end

    EA -->|_to_model| EAM
    EAM -->|_to_entity| EA
```

La conversión `UUID ↔ str` se hace explícitamente en los mappers:

```python
def _to_model(entity: EmpresaAuditora) -> EmpresaAuditoraModel:
    return EmpresaAuditoraModel(
        id=str(entity.id),     # UUID → str
        ...
    )

def _to_entity(model: EmpresaAuditoraModel) -> EmpresaAuditora:
    return EmpresaAuditora(
        id=UUID(model.id),     # str → UUID
        ...
    )
```

## Unit of Work

Orquesta la sesión de SQLAlchemy y expone todos los repositorios del módulo. Garantiza que múltiples operaciones sobre distintos repositorios compartan la misma transacción.

### Clase

```python
class UnitOfWork:
    _session: Session
    empresas_auditoras: SqlAlchemyEmpresaAuditoraRepository
    empresas_auditadas: SqlAlchemyEmpresaAuditadaRepository
    empleados:          SqlAlchemyEmpleadoRepository

    def commit(self)    # session.commit()
    def rollback(self)  # session.rollback()
```

### Diagrama de relaciones

```mermaid
classDiagram
    class UnitOfWork {
        +empresas_auditoras: SqlAlchemyEmpresaAuditoraRepository
        +empresas_auditadas: SqlAlchemyEmpresaAuditadaRepository
        +empleados: SqlAlchemyEmpleadoRepository
        +commit()
        +rollback()
        -_session: Session
    }

    class SqlAlchemyEmpresaAuditoraRepository {
        +guardar(EmpresaAuditora) EmpresaAuditora
        +obtener_por_id(str) EmpresaAuditora?
        +obtener_todos() list~EmpresaAuditora~
        +editar(EmpresaAuditora) EmpresaAuditora
        +eliminar(str)
        -_session: Session
    }

    class SqlAlchemyEmpresaAuditadaRepository {
        +guardar(EmpresaAuditada) EmpresaAuditada
        +obtener_por_id(str) EmpresaAuditada?
        +obtener_todos() list~EmpresaAuditada~
        +editar(EmpresaAuditada) EmpresaAuditada
        +eliminar(str)
        -_session: Session
    }

    class SqlAlchemyEmpleadoRepository {
        +guardar(Empleado) Empleado
        +obtener_por_id(str) Empleado?
        +obtener_todos() list~Empleado~
        +editar(Empleado) Empleado
        +eliminar(str)
        -_session: Session
    }

    class Session {
        +add()
        +merge()
        +delete()
        +get()
        +query()
        +commit()
        +rollback()
    }

    UnitOfWork --> SqlAlchemyEmpresaAuditoraRepository : crea
    UnitOfWork --> SqlAlchemyEmpresaAuditadaRepository : crea
    UnitOfWork --> SqlAlchemyEmpleadoRepository : crea
    UnitOfWork --> Session : comparte
    SqlAlchemyEmpresaAuditoraRepository --> Session : usa
    SqlAlchemyEmpresaAuditadaRepository --> Session : usa
    SqlAlchemyEmpleadoRepository --> Session : usa
```

## Casos de uso

Todos siguen el mismo patrón: reciben `UnitOfWork` por constructor, operan sobre `self.uow.<repositorio>`, y llaman `self.uow.commit()` si hay escritura.

| Caso de uso | Método | Escritura |
|---|---|---|
| `CreateEmpresaAuditora` | `create(datos)` | Sí |
| `EditEmpresaAuditora` | `execute(id, datos)` | Sí |
| `EliminateEmpresaAuditora` | `execute(id)` | Sí |
| `ListEmpresaAuditora` | `execute()` | No |
| `ObtenerIdEmpresaAuditora` | `execute(id)` | No |

(Idéntico para `EmpresaAuditada` y `Empleado`)

### Ejemplo: crear una empresa auditora

```python
class CreateEmpresaAuditora:
    def __init__(self, uow: UnitOfWork) -> None:
        self.uow = uow

    def create(self, datos) -> EmpresaAuditora:
        entity = EmpresaAuditora(
            cif=datos.cif,
            nombre=datos.nombre,
            razon_social=datos.razon_social,
            cnae=datos.cnae,
            direccion=datos.direccion,
            codigo_postal=datos.codigo_postal,
        )
        self.uow.empresas_auditoras.guardar(entity)
        self.uow.commit()
        return entity
```

## Cómo usar en un endpoint FastAPI

```python
from fastapi import APIRouter, Depends
from src.shared.database import get_db
from src.shared.uow import UnitOfWork
from src.modules.organization.application.uses_cases.empresa_auditora.create_empresa_auditora import (
    CreateEmpresaAuditora,
)

router = APIRouter(prefix="/empresas-auditoras", tags=["Empresas Auditoras"])


def get_uow(db=Depends(get_db)):
    try:
        yield UnitOfWork(db)
    finally:
        db.close()


@router.post("/")
def create(data: SomeSchema, uow: UnitOfWork = Depends(get_uow)):
    use_case = CreateEmpresaAuditora(uow)
    return use_case.create(data)
```

## Base de datos compartida

Todos los modelos heredan de la misma `Base` definida en `src/shared/database.py`:

```mermaid
erDiagram
    EmpresaAuditoraModel {
        str id PK
        str cif
        str nombre
        str razon_social
        str cnae
        str direccion
        int codigo_postal
    }
    EmpresaAuditadaModel {
        str id PK
        str cif
        str direccion
        int codigo_postal
        str poblacion
        str provincia
    }
    EmpresaAuditadaAreaModel {
        str id PK
        str empresa_auditada_id FK
        int orden
        str nombre
    }
    EmpresaAuditadaContactoModel {
        str id PK
        str empresa_auditada_id FK
        int orden
        str nombre
        str cargo
        str departamento
        str telefono
        str email
    }
    EmpleadoModel {
        str id PK
        str nombre
        str apellido
        str cargo
        str email
        int telefono
    }
```

Los `id` se almacenan como `str` (UUID en formato texto). Las entidades de dominio usan `UUID` nativo; la conversión ocurre en los mappers de los repositorios concretos.
