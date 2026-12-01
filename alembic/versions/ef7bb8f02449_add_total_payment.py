"""add total payment

Revision ID: ef7bb8f02449
Revises: 23f0ae75afe7
Create Date: 2026-12-01 23:48:59.904343

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'ef7bb8f02449'
down_revision: Union[str, Sequence[str], None] = '23f0ae75afe7'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
