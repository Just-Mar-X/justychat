"""add is_read to messages

Revision ID: 8eac5580f8a4
Revises: 0927e37acdef
Create Date: 2026-07-22 17:59:37.398042

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '8eac5580f8a4'
down_revision: Union[str, Sequence[str], None] = '0927e37acdef'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
