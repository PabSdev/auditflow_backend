import asyncio
from uuid import uuid4

from fastapi.testclient import TestClient
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker

from main import app
from src.shared.database import Base, get_db


def test_api():
    engine = create_async_engine("sqlite+aiosqlite:///:memory:", echo=False)
    async_session = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

    async def init_db():
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)

    asyncio.run(init_db())

    async def override_get_db():
        async with async_session() as session:
            yield session

    app.dependency_overrides[get_db] = override_get_db

    client = TestClient(app)

    empresa_id = str(uuid4())
    auditor_id = str(uuid4())

    # 1. POST /formularios/
    payload = {
        "empresa_auditada_id": empresa_id,
        "empleado_auditor_id": auditor_id,
        "tipo": "0-1",
        "anio": 2026,
        "fecha_presentacion": "2026-08-10",
    }
    response = client.post("/formularios/", json=payload)
    assert response.status_code == 201, response.text
    data = response.json()
    form_id = data["id"]
    assert data["tipo"] == "0-1"
    assert data["anio"] == 2026
    assert data["fecha_presentacion"] == "2026-08-10"

    # 2. GET /formularios/
    response = client.get("/formularios/")
    assert response.status_code == 200
    forms = response.json()
    assert len(forms) == 1

    # 3. GET /formularios/{id}
    response = client.get(f"/formularios/{form_id}")
    assert response.status_code == 200
    assert response.json()["id"] == form_id

    # 4. PUT /formularios/{id}
    update_payload = {
        "id": form_id,
        "empresa_auditada_id": empresa_id,
        "empleado_auditor_id": auditor_id,
        "tipo": "0-2",
        "anio": 2027,
        "fecha_presentacion": "2027-01-01",
    }
    response = client.put(f"/formularios/{form_id}", json=update_payload)
    assert response.status_code == 200
    assert response.json()["tipo"] == "0-2"

    # 5. DELETE /formularios/{id}
    response = client.delete(f"/formularios/{form_id}")
    assert response.status_code == 204

    # Verify deleted
    response = client.get("/formularios/")
    assert response.status_code == 200
    assert len(response.json()) == 0

    print("✓ All HTTP API Endpoints tested successfully!")


if __name__ == "__main__":
    test_api()
