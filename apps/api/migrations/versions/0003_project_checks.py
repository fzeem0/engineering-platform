"""Project acceptance checks.

Revision ID: 0003_project_checks
Revises: 0002_auth_attempts
Create Date: 2026-12-11
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "0003_project_checks"
down_revision: str | None = "0002_auth_attempts"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.create_table(
        "project_checks",
        sa.Column("id", sa.Uuid(), primary_key=True),
        sa.Column(
            "project_version_id", sa.Uuid(), sa.ForeignKey("project_versions.id"), nullable=False
        ),
        sa.Column("check_id", sa.String(length=120), nullable=False),
        sa.Column("description", sa.Text(), nullable=False, server_default=""),
        sa.Column("implemented", sa.Boolean(), nullable=False, server_default=sa.false()),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.UniqueConstraint("project_version_id", "check_id", name="uq_version_check"),
    )
    op.create_index(
        "ix_project_checks_project_version_id", "project_checks", ["project_version_id"]
    )


def downgrade() -> None:
    op.drop_index("ix_project_checks_project_version_id", table_name="project_checks")
    op.drop_table("project_checks")
