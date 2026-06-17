"""add psychiatrist_id to assessment_sessions

Revision ID: a8f3c2e91b04
Revises: 477701d499b1
Create Date: 2026-06-03 16:30:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "a8f3c2e91b04"
down_revision: Union[str, None] = "ea115134ebf3"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        "assessment_sessions",
        sa.Column("psychiatrist_id", sa.Integer(), nullable=True),
    )
    op.create_foreign_key(
        "fk_assessment_sessions_psychiatrist_id_users",
        "assessment_sessions",
        "users",
        ["psychiatrist_id"],
        ["id"],
    )


def downgrade() -> None:
    op.drop_constraint(
        "fk_assessment_sessions_psychiatrist_id_users",
        "assessment_sessions",
        type_="foreignkey",
    )
    op.drop_column("assessment_sessions", "psychiatrist_id")
