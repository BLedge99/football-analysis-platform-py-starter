"""add standings snapshot unique constraint

Revision ID: 69abf5fbc241
Revises: 0001_initial_schema
Create Date: 2026-12-09 17:31:34.720309

"""

from typing import Sequence, Union

from alembic import op


# revision identifiers, used by Alembic.
revision: str = "69abf5fbc241"
down_revision: Union[str, Sequence[str], None] = "0001_initial_schema"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    with op.batch_alter_table("standings_snapshots", schema=None) as batch_op:
        batch_op.create_unique_constraint(
            "standings_unique_constraint",
            ["competition_id", "season", "captured_at", "team_id"],
        )


def downgrade() -> None:
    with op.batch_alter_table("standings_snapshots", schema=None) as batch_op:
        batch_op.drop_constraint(
            "standings_unique_constraint",
            type_="unique",
        )
