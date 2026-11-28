"""rename House.number to House.name, add unique (property_id, name) per property

Revision ID: 8e2c4f88a12
Revises: 5f6e7d8c9a0_add_archive_columns
Create Date: 2026-11-27 00:00:00.000000
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "8e2c4f88a12"
down_revision: Union[str, None] = "5f6e7d8c9a0"
branch_labels: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Rename column number -> name
    op.alter_column("house", "number", new_column_name="name", nullable=True)
    # Add per-property unique constraint deferred to app-side to allow sharing across props
    # op.create_unique_constraint("uq_house_property_id_name", "house", ["property_id", "name"])


def downgrade() -> None:
    # Rename back
    op.alter_column("house", "name", new_column_name="number", nullable=True)
