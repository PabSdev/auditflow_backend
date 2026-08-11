"""add empresa_auditada areas y contactos

Revision ID: b1c2d3e4f5a6
Revises: a750bec4b736
Create Date: 2026-07-29 12:00:00.000000

"""
from collections.abc import Sequence

import sqlalchemy as sa

from alembic import op

# revision identifiers, used by Alembic.
revision: str = 'b1c2d3e4f5a6'
down_revision: str | Sequence[str] | None = 'a750bec4b736'
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table('empresa_auditada_areas',
    sa.Column('id', sa.String(), nullable=False),
    sa.Column('empresa_auditada_id', sa.String(), nullable=False),
    sa.Column('orden', sa.Integer(), nullable=False),
    sa.Column('nombre', sa.String(), nullable=False),
    sa.ForeignKeyConstraint(['empresa_auditada_id'], ['empresas_auditadas.id'], ),
    sa.PrimaryKeyConstraint('id')
    )
    op.create_table('empresa_auditada_contactos',
    sa.Column('id', sa.String(), nullable=False),
    sa.Column('empresa_auditada_id', sa.String(), nullable=False),
    sa.Column('orden', sa.Integer(), nullable=False),
    sa.Column('nombre', sa.String(), nullable=False),
    sa.Column('cargo', sa.String(), nullable=False),
    sa.Column('departamento', sa.String(), nullable=False),
    sa.Column('telefono', sa.String(), nullable=False),
    sa.Column('email', sa.String(), nullable=False),
    sa.ForeignKeyConstraint(['empresa_auditada_id'], ['empresas_auditadas.id'], ),
    sa.PrimaryKeyConstraint('id')
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table('empresa_auditada_contactos')
    op.drop_table('empresa_auditada_areas')
