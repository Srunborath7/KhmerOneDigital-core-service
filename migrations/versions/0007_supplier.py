"""Create supplier_types and suppliers tables.

Revision ID: 0007
Revises: 0006
Create Date: 2026-12-21
"""

from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

revision: str = "0007"
down_revision: Union[str, None] = "0006"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "supplier_types",
        sa.Column(
            "id",
            postgresql.UUID(as_uuid=True),
            server_default=sa.text("gen_random_uuid()"),
            nullable=False,
        ),
        sa.Column("name", sa.String(length=100), nullable=False),
        sa.Column("description", sa.String(length=255), nullable=True),
        sa.Column(
            "is_active",
            sa.Boolean(),
            server_default=sa.text("true"),
            nullable=False,
        ),
        sa.Column("create_by", postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column("company_code", sa.String(length=64), nullable=True),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
            nullable=False,
        ),
        sa.Column("deleted_at", sa.DateTime(timezone=True), nullable=True),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint(
            "company_code", "name", name="uq_supplier_types_company_name"
        ),
    )
    op.create_index("ix_supplier_types_name", "supplier_types", ["name"], unique=False)
    op.create_index(
        "ix_supplier_types_create_by", "supplier_types", ["create_by"], unique=False
    )
    op.create_index(
        "ix_supplier_types_company_code",
        "supplier_types",
        ["company_code"],
        unique=False,
    )

    op.create_table(
        "suppliers",
        sa.Column(
            "id",
            postgresql.UUID(as_uuid=True),
            server_default=sa.text("gen_random_uuid()"),
            nullable=False,
        ),
        sa.Column("code", sa.String(length=64), nullable=True),
        sa.Column("name", sa.String(length=150), nullable=False),
        sa.Column("supplier_type_id", postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column("contact_name", sa.String(length=150), nullable=True),
        sa.Column("phone", sa.String(length=50), nullable=True),
        sa.Column("email", sa.String(length=150), nullable=True),
        sa.Column("address", sa.String(length=255), nullable=True),
        sa.Column("tax_id", sa.String(length=64), nullable=True),
        sa.Column("notes", sa.String(length=500), nullable=True),
        sa.Column(
            "is_active",
            sa.Boolean(),
            server_default=sa.text("true"),
            nullable=False,
        ),
        sa.Column("create_by", postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column("company_code", sa.String(length=64), nullable=True),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
            nullable=False,
        ),
        sa.Column("deleted_at", sa.DateTime(timezone=True), nullable=True),
        sa.ForeignKeyConstraint(
            ["supplier_type_id"], ["supplier_types.id"], ondelete="SET NULL"
        ),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("company_code", "name", name="uq_suppliers_company_name"),
    )
    op.create_index("ix_suppliers_code", "suppliers", ["code"], unique=False)
    op.create_index("ix_suppliers_name", "suppliers", ["name"], unique=False)
    op.create_index(
        "ix_suppliers_supplier_type_id",
        "suppliers",
        ["supplier_type_id"],
        unique=False,
    )
    op.create_index("ix_suppliers_create_by", "suppliers", ["create_by"], unique=False)
    op.create_index(
        "ix_suppliers_company_code", "suppliers", ["company_code"], unique=False
    )


def downgrade() -> None:
    op.drop_index("ix_suppliers_company_code", table_name="suppliers")
    op.drop_index("ix_suppliers_create_by", table_name="suppliers")
    op.drop_index("ix_suppliers_supplier_type_id", table_name="suppliers")
    op.drop_index("ix_suppliers_name", table_name="suppliers")
    op.drop_index("ix_suppliers_code", table_name="suppliers")
    op.drop_table("suppliers")

    op.drop_index("ix_supplier_types_company_code", table_name="supplier_types")
    op.drop_index("ix_supplier_types_create_by", table_name="supplier_types")
    op.drop_index("ix_supplier_types_name", table_name="supplier_types")
    op.drop_table("supplier_types")
