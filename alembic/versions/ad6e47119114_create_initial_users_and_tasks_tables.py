
"""create initial users and tasks tables

Revision ID: ad6e47119114
Revises:
"""

from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa

revision: str = 'ad6e47119114'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        'users',
        sa.Column('id', sa.Integer(), primary_key=True, index=True),
        sa.Column('email', sa.String(), nullable=False, unique=True),
        sa.Column('username', sa.String(), nullable=False, unique=True),
        sa.Column('first_name', sa.String(), nullable=False),
        sa.Column('last_name', sa.String(), nullable=False),
        sa.Column('hashed_password', sa.String(), nullable=False),
        sa.Column('role', sa.String(), server_default='user'),
        sa.Column('is_active', sa.Boolean(), server_default=sa.true())
    )

    op.create_table(
        'tasks',
        sa.Column('id', sa.Integer(), primary_key=True, index=True),
        sa.Column('description', sa.String()),
        sa.Column('title', sa.String()),
        sa.Column('priority', sa.Integer()),
        sa.Column('complete', sa.Boolean(), server_default=sa.false())
    )


def downgrade() -> None:
    op.drop_table('tasks')
    op.drop_table('users')
