"""Remove Expense tables and state; maintenance costs will go through the maintenance module.

Revision ID: 4a9b8c7d2e1
Revises: 39b2ef8d4e5
Create Date: 2026-11-27 17:30:00.000000

"""
from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '4a9b8c7d2e1'
down_revision: Union[str, Sequence[str], None] = '39b2ef8d4e5'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    conn = op.get_bind()
    inspector = sa.inspect(conn)
    tables = inspector.get_table_names()

    # Drop enum types
    if conn.dialect.name == 'postgresql':
        for enum_name in ('expensepaymentmethod','expensestatus','expensecategory'):
            op.execute(f"DROP TYPE IF EXISTS {enum_name} CASCADE;")

    # Drop expense table if exists
    if 'expense' in tables:
        op.drop_table('expense')


def downgrade() -> None:
    pass  # no-op; restoration is manual if needed
