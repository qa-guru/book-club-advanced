"""add club creator

Клубы, созданные пользователями, принадлежат создателю: редактировать и
удалять их может только он. У сидированных клубов создателя нет (NULL) —
они доступны только для чтения всем.

Revision ID: a1b2c3d4e5f6
Revises: f7a8b9c0d1e2
Create Date: 2026-12-28 08:00:00.000000

"""

from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

revision: str = "a1b2c3d4e5f6"
down_revision: Union[str, Sequence[str], None] = "f7a8b9c0d1e2"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        "clubs",
        sa.Column("creator_id", sa.Integer(), nullable=True),
    )
    op.create_foreign_key(
        "fk_clubs_creator_id_users",
        "clubs",
        "users",
        ["creator_id"],
        ["id"],
        ondelete="SET NULL",
    )


def downgrade() -> None:
    op.drop_constraint("fk_clubs_creator_id_users", "clubs", type_="foreignkey")
    op.drop_column("clubs", "creator_id")
