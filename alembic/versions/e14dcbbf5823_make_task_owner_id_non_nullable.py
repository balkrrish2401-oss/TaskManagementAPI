"""Make task owner_id non-nullable

Revision ID: e14dcbbf5823
Revises: f6846da2b06d
Create Date: 2026-12-24 12:22:25.570412

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

from models import Task

# revision identifiers, used by Alembic.
revision: str = 'e14dcbbf5823'
down_revision: Union[str, Sequence[str], None] = 'f6846da2b06d'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.alter_column('tasks', 'owner_id', existing_type=sa.Integer(), nullable=False)


def downgrade() -> None:
    """Downgrade schema."""
    op.alter_column('tasks', 'owner_id', existing_type=sa.Integer(), nullable=True)
