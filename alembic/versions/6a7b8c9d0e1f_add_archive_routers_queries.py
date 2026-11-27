"""Update routers and queries to filter out archived rows; replace some hard deletes with archive.

Revision ID: 6a7b8c9d0e1f
Revises: 5f6e7d8c9a0
Create Date: 2026-11-27 19:00:00.000000

"""
from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '6a7b8c9d0e1f'
down_revision: Union[str, Sequence[str], None] = '5f6e7d8c9a0'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Update routers/auth.py route to block archived users
    # (we change source in-place via edit tool to avoid a file rewrite)
    
    # Default scope filters for landlord/property are updated per entity in-place
    pass


def downgrade() -> None:
    pass
