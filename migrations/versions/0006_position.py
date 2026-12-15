"""Create positions table.

Revision ID: 0006
Revises: 0005
Create Date: 2026-12-15
"""

from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

revision: str = "0006"
down_revision: Union[str, None] = "0005"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "positions",
        sa.Column(
            "id",
            postgresql.UUID(as_uuid=True),
            server_default=sa.text("gen_random_uuid()"),
            nullable=False,
        ),
        sa.Column("name", sa.String(length=100), nullable=False),
        sa.Column("description", sa.String(length=255), nullable=True),
        sa.Column("is_active", sa.Boolean(), server_default=sa.text("true"), nullable=False),
        sa.Column("create_by", postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column("company_code", sa.String(length=64), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("deleted_at", sa.DateTime(timezone=True), nullable=True),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("company_code", "name", name="uq_positions_company_name"),
    )
    op.create_index("ix_positions_name", "positions", ["name"], unique=False)
    op.create_index("ix_positions_create_by", "positions", ["create_by"], unique=False)
    op.create_index("ix_positions_company_code", "positions", ["company_code"], unique=False)


def downgrade() -> None:
    op.drop_index("ix_positions_company_code", table_name="positions")
    op.drop_index("ix_positions_create_by", table_name="positions")
    op.drop_index("ix_positions_name", table_name="positions")
    op.drop_table("positions")
