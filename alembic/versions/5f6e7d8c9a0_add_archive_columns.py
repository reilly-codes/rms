"""Add is_archived and archived_at columns to User, Property, House, Tenant for soft deletes

Revision ID: 5f6e7d8c9a0
Revises: 4a9b8c7d2e1
Create Date: 2026-11-27 18:00:00.000000

"""
from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '5f6e7d8c9a0'
down_revision: Union[str, Sequence[str], None] = '4a9b8c7d2e1'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # User
    op.add_column('user', sa.Column('is_archived', sa.Boolean(), nullable=True, server_default='False'))
    op.add_column('user', sa.Column('archived_at', sa.DateTime(), nullable=True))
    op.alter_column('user', 'is_archived', server_default=None)

    # Property
    op.add_column('property', sa.Column('is_archived', sa.Boolean(), nullable=True, server_default='False'))
    op.add_column('property', sa.Column('archived_at', sa.DateTime(), nullable=True))
    op.alter_column('property', 'is_archived', server_default=None)

    # House
    op.add_column('house', sa.Column('is_archived', sa.Boolean(), nullable=True, server_default='False'))
    op.add_column('house', sa.Column('archived_at', sa.DateTime(), nullable=True))
    op.alter_column('house', 'is_archived', server_default=None)

    # Tenant
    op.add_column('tenant', sa.Column('is_archived', sa.Boolean(), nullable=True, server_default='False'))
    op.add_column('tenant', sa.Column('archived_at', sa.DateTime(), nullable=True))
    op.alter_column('tenant', 'is_archived', server_default=None)


def downgrade() -> None:
    # Remove added columns (reverse applies; not all may exist everywhere)
    for table in ('tenant', 'house', 'property', 'user'):
        op.drop_column(table, 'archived_at')
        op.drop_column(table, 'is_archived')
