"""Create branch table.

Revision ID: 0004
Revises: 0003
Create Date: 2026-12-11
"""

from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

revision: str = "0004"
down_revision: Union[str, None] = "0003"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "branch",
        sa.Column(
            "id",
            postgresql.UUID(as_uuid=True),
            server_default=sa.text("gen_random_uuid()"),
            nullable=False,
        ),
        sa.Column("company_id", postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column("name", sa.String(length=50), nullable=False),
        sa.Column("code", sa.String(length=32), nullable=False),
        sa.Column("address", sa.String(length=250), nullable=True),
        sa.Column("phone", sa.String(length=20), nullable=True),
        sa.Column("email", sa.String(length=191), nullable=True),
        sa.Column("website", sa.JSON(), nullable=True),
        sa.Column("owner_name", sa.String(length=100), nullable=True),
        sa.Column("owner_phone", sa.String(length=20), nullable=True),
        sa.Column("owner_email", sa.String(length=191), nullable=True),
        sa.Column("is_active", sa.Boolean(), server_default=sa.text("true"), nullable=False),
        sa.Column("create_by", postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column("company_code", sa.String(length=64), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("deleted_at", sa.DateTime(timezone=True), nullable=True),
        sa.ForeignKeyConstraint(
            ["company_id"],
            ["company_profile.id"],
            name="fk_branch_company_id_company_profile",
            ondelete="SET NULL",
        ),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("phone", name="uq_branch_phone"),
    )
    op.create_index("ix_branch_code", "branch", ["code"], unique=True)
    op.create_index("ix_branch_company_code", "branch", ["company_code"], unique=False)
    op.create_index("ix_branch_company_id", "branch", ["company_id"], unique=False)
    op.create_index("ix_branch_create_by", "branch", ["create_by"], unique=False)
    op.create_index("ix_branch_email", "branch", ["email"], unique=True)
    op.create_index("ix_branch_name", "branch", ["name"], unique=True)


def downgrade() -> None:
    op.drop_index("ix_branch_name", table_name="branch")
    op.drop_index("ix_branch_email", table_name="branch")
    op.drop_index("ix_branch_create_by", table_name="branch")
    op.drop_index("ix_branch_company_id", table_name="branch")
    op.drop_index("ix_branch_company_code", table_name="branch")
    op.drop_index("ix_branch_code", table_name="branch")
    op.drop_table("branch")
