"""Make task owner_id non-nullable

Revision ID: e14dcbbf5823
Revises: f6846da2b06d
Create Date: 2026-12-24 12:22:25.570412

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'e14dcbbf5823'
down_revision: Union[str, Sequence[str], None] = 'f6846da2b06d'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None



def upgrade() -> None:
    op.add_column(
        'tasks',
        sa.Column('owner_id', sa.Integer(), nullable=True)
    )
    op.create_foreign_key(
        'fk_tasks_owner_id_users',
        'tasks',
        'users',
        ['owner_id'],
        ['id']
    )
    op.alter_column(
        'tasks',
        'owner_id',
        existing_type=sa.Integer(),
        nullable=False
    )


def downgrade() -> None:
    op.drop_constraint(
        'fk_tasks_owner_id_users',
        'tasks',
        type_='foreignkey'
    )
    op.drop_column('tasks', 'owner_id')
