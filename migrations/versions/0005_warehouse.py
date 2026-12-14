"""Create warehouses table.

Revision ID: 0005
Revises: 0004
Create Date: 2026-12-14
"""

from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

revision: str = "0005"
down_revision: Union[str, None] = "0004"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "warehouses",
        sa.Column(
            "id",
            postgresql.UUID(as_uuid=True),
            server_default=sa.text("gen_random_uuid()"),
            nullable=False,
        ),
        sa.Column("branch_id", postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column("company_id", postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column("code", sa.String(length=32), nullable=False),
        sa.Column("name", sa.String(length=100), nullable=False),
        sa.Column("warehouse_type", sa.String(length=32), server_default=sa.text("'main'"), nullable=False),
        sa.Column("address", sa.String(length=255), nullable=True),
        sa.Column("manager_id", postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column("phone", sa.String(length=20), nullable=True),
        sa.Column("email", sa.String(length=191), nullable=True),
        sa.Column("description", sa.String(length=255), nullable=True),
        sa.Column("is_active", sa.Boolean(), server_default=sa.text("true"), nullable=False),
        sa.Column("create_by", postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column("company_code", sa.String(length=64), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("deleted_at", sa.DateTime(timezone=True), nullable=True),
        sa.ForeignKeyConstraint(
            ["branch_id"],
            ["branch.id"],
            name="fk_warehouses_branch_id_branch",
            ondelete="SET NULL",
        ),
        sa.ForeignKeyConstraint(
            ["company_id"],
            ["company_profile.id"],
            name="fk_warehouses_company_id_company_profile",
            ondelete="SET NULL",
        ),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index("ix_warehouses_branch_id", "warehouses", ["branch_id"], unique=False)
    op.create_index("ix_warehouses_code", "warehouses", ["code"], unique=True)
    op.create_index("ix_warehouses_company_id", "warehouses", ["company_id"], unique=False)
    op.create_index("ix_warehouses_company_code", "warehouses", ["company_code"], unique=False)
    op.create_index("ix_warehouses_create_by", "warehouses", ["create_by"], unique=False)
    op.create_index("ix_warehouses_manager_id", "warehouses", ["manager_id"], unique=False)
    op.create_index("ix_warehouses_name", "warehouses", ["name"], unique=True)


def downgrade() -> None:
    op.drop_index("ix_warehouses_name", table_name="warehouses")
    op.drop_index("ix_warehouses_manager_id", table_name="warehouses")
    op.drop_index("ix_warehouses_create_by", table_name="warehouses")
    op.drop_index("ix_warehouses_company_code", table_name="warehouses")
    op.drop_index("ix_warehouses_company_id", table_name="warehouses")
    op.drop_index("ix_warehouses_code", table_name="warehouses")
    op.drop_index("ix_warehouses_branch_id", table_name="warehouses")
    op.drop_table("warehouses")
