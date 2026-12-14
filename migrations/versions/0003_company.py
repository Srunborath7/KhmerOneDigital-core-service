"""Create company_profile table.

Revision ID: 0003
Revises: 0002
Create Date: 2026-12-11
"""

from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

revision: str = "0003"
down_revision: Union[str, None] = "0002"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "company_profile",
        sa.Column(
            "id",
            postgresql.UUID(as_uuid=True),
            server_default=sa.text("gen_random_uuid()"),
            nullable=False,
        ),
        sa.Column("code", sa.String(length=32), nullable=False),
        sa.Column("name", sa.String(length=100), nullable=False),
        sa.Column("legal_name", sa.String(length=100), nullable=False),
        sa.Column("business_type", sa.String(length=50), nullable=False),
        sa.Column("industry", sa.String(length=50), nullable=False),
        sa.Column("registration_no", sa.String(length=20), nullable=True),
        sa.Column("tax_id", sa.String(length=20), nullable=True),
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
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("registration_no", name="uq_company_profile_registration_no"),
        sa.UniqueConstraint("tax_id", name="uq_company_profile_tax_id"),
        sa.UniqueConstraint("phone", name="uq_company_profile_phone"),
    )
    op.create_index("ix_company_profile_code", "company_profile", ["code"], unique=True)
    op.create_index("ix_company_profile_company_code", "company_profile", ["company_code"], unique=False)
    op.create_index("ix_company_profile_create_by", "company_profile", ["create_by"], unique=False)
    op.create_index("ix_company_profile_email", "company_profile", ["email"], unique=True)
    op.create_index("ix_company_profile_legal_name", "company_profile", ["legal_name"], unique=True)
    op.create_index("ix_company_profile_name", "company_profile", ["name"], unique=False)


def downgrade() -> None:
    op.drop_index("ix_company_profile_name", table_name="company_profile")
    op.drop_index("ix_company_profile_legal_name", table_name="company_profile")
    op.drop_index("ix_company_profile_email", table_name="company_profile")
    op.drop_index("ix_company_profile_create_by", table_name="company_profile")
    op.drop_index("ix_company_profile_company_code", table_name="company_profile")
    op.drop_index("ix_company_profile_code", table_name="company_profile")
    op.drop_table("company_profile")
