"""add formularios table

Revision ID: c3d4e5f6a7b8
Revises: b1c2d3e4f5a6
Create Date: 2026-08-10 00:00:00.000000

"""
from collections.abc import Sequence

import sqlalchemy as sa

from alembic import op

# revision identifiers, used by Alembic.
revision: str = "c3d4e5f6a7b8"
down_revision: str | Sequence[str] | None = "b1c2d3e4f5a6"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        "formularios",
        sa.Column("id", sa.String(), nullable=False),
        sa.Column("empresa_auditada_id", sa.String(), nullable=False),
        sa.Column("empleado_auditor_id", sa.String(), nullable=False),
        sa.Column("tipo", sa.String(), nullable=False),
        sa.Column("anio", sa.Integer(), nullable=False),
        sa.Column("fecha_presentacion", sa.Date(), nullable=True),
        sa.ForeignKeyConstraint(["empresa_auditada_id"], ["empresas_auditadas.id"]),
        sa.ForeignKeyConstraint(["empleado_auditor_id"], ["empleados.id"]),
        sa.PrimaryKeyConstraint("id"),
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table("formularios")
