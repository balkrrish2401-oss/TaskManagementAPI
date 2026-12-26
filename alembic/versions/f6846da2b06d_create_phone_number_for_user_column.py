"""Create phone number for user column

Revision ID: f6846da2b06d
Revises: 
Create Date: 2026-12-22 10:56:45.380485

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'f6846da2b06d'
down_revision: Union[str, Sequence[str], None] = 'ad6e47119114'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column("users", sa.Column("phone_number", sa.String(), nullable=True))



def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column("users", "phone_number")
