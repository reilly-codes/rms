"""remove subscriptions and account table, move business_name to user

Revision ID: e1a8b3c4d5f6
Revises: 3c93b6b3da6f
Create Date: 2026-11-27 16:30:00.000000

"""
from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'e1a8b3c4d5f6'
down_revision: Union[str, Sequence[str], None] = '3c93b6b3da6f'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # 1. Drop subscription table if exists
    conn = op.get_bind()
    inspector = sa.inspect(conn)
    tables = inspector.get_table_names()

    if 'subscription' in tables:
        op.drop_table('subscription')

    # 2. Drop account table if exists
    if 'account' in tables:
        op.drop_table('account')

    # Drop accounttype enum if on Postgres
    if conn.dialect.name == 'postgresql':
        op.execute("DROP TYPE IF EXISTS accounttype CASCADE;")



def downgrade() -> None:
    pass  # no-op: see the forward migration for full remove/recreate content