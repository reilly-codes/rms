"""Remove M-Pesa STK push tables and state, keep plain method 'M-Pesa' on receipts/invoices

Revision ID: 39b2ef8d4e5
Revises: e1a8b3c4d5f6
Create Date: 2026-11-27 17:00:00.000000

"""
from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '39b2ef8d4e5'
down_revision: Union[str, Sequence[str], None] = 'e1a8b3c4d5f6'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    conn = op.get_bind()
    inspector = sa.inspect(conn)
    tables = inspector.get_table_names()

    # Drop mpesa_stk_request table if exists
    if 'mpesa_stk_request' in tables:
        op.drop_table('mpesa_stk_request')

    # Drop MpesaRequestStatus and MpesaPurpose enums if on Postgres
    if conn.dialect.name == 'postgresql':
        op.execute("DROP TYPE IF EXISTS mpesarequeststatus CASCADE;")
        op.execute("DROP TYPE IF EXISTS mpesapurpose CASCADE;")



def downgrade() -> None:
    pass  # no-op: payment method 'M-Pesa' remains on invoices/payments
