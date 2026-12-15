"""Create employees table.

Revision ID: 0001
Revises:
Create Date: 2026-12-10
"""

from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

revision: str = "0001"
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "employees_type",
        sa.Column(
            "id",
            postgresql.UUID(as_uuid=True),
            server_default=sa.text("gen_random_uuid()"),
            nullable=False,
        ),
        sa.Column("name", sa.String(length=50), nullable=False),
        sa.Column("description", sa.String(length=255), nullable=True),
        sa.Column("is_active", sa.Boolean(), server_default=sa.text("true"), nullable=False),
        sa.Column("create_by", postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column("company_code", sa.String(length=64), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("deleted_at", sa.DateTime(timezone=True), nullable=True),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("company_code", "name", name="uq_employees_type_company_name"),
    )
    op.create_index("ix_employees_type_name", "employees_type", ["name"], unique=False)
    op.create_index("ix_employees_type_create_by", "employees_type", ["create_by"], unique=False)
    op.create_index("ix_employees_type_company_code", "employees_type", ["company_code"], unique=False)

    op.create_table(
        "employees",
        sa.Column(
            "id",
            postgresql.UUID(as_uuid=True),
            server_default=sa.text("gen_random_uuid()"),
            nullable=False,
        ),
        sa.Column("auth_account_id", postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column("employee_code", sa.String(length=32), nullable=False),
        sa.Column("first_name", sa.String(length=100), nullable=False),
        sa.Column("last_name", sa.String(length=100), nullable=False),
        sa.Column("email", sa.String(length=191), nullable=False),
        sa.Column("phone_number", sa.String(length=20), nullable=True),
        sa.Column("gender", sa.String(length=16), nullable=True),
        sa.Column("date_of_birth", sa.Date(), nullable=True),
        sa.Column("hire_date", sa.Date(), nullable=False),
        sa.Column("position_id", postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column("employee_type_id", postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column("position", sa.String(length=100), nullable=True),
        sa.Column("employment_type", sa.String(length=32), server_default=sa.text("'full_time'"), nullable=False),
        sa.Column("status", sa.String(length=32), server_default=sa.text("'active'"), nullable=False),
        sa.Column("address", sa.String(length=255), nullable=True),
        sa.Column("is_active", sa.Boolean(), server_default=sa.text("true"), nullable=False),
        sa.Column("create_by", postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column("company_code", sa.String(length=64), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("deleted_at", sa.DateTime(timezone=True), nullable=True),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index("ix_employees_auth_account_id", "employees", ["auth_account_id"], unique=True)
    op.create_index("ix_employees_company_code", "employees", ["company_code"], unique=False)
    op.create_index("ix_employees_create_by", "employees", ["create_by"], unique=False)
    op.create_index("ix_employees_email", "employees", ["email"], unique=True)
    op.create_index("ix_employees_employee_code", "employees", ["employee_code"], unique=True)
    op.create_index("ix_employees_phone_number", "employees", ["phone_number"], unique=True)
    op.create_index("ix_employees_position_id", "employees", ["position_id"], unique=False)
    op.create_index("ix_employees_employee_type_id", "employees", ["employee_type_id"], unique=False)
    op.create_index("ix_employees_status_active", "employees", ["status", "is_active"], unique=False)


def downgrade() -> None:
    op.drop_index("ix_employees_status_active", table_name="employees")
    op.drop_index("ix_employees_employee_type_id", table_name="employees")
    op.drop_index("ix_employees_position_id", table_name="employees")
    op.drop_index("ix_employees_phone_number", table_name="employees")
    op.drop_index("ix_employees_employee_code", table_name="employees")
    op.drop_index("ix_employees_email", table_name="employees")
    op.drop_index("ix_employees_create_by", table_name="employees")
    op.drop_index("ix_employees_company_code", table_name="employees")
    op.drop_index("ix_employees_auth_account_id", table_name="employees")
    op.drop_table("employees")

    op.drop_index("ix_employees_type_company_code", table_name="employees_type")
    op.drop_index("ix_employees_type_create_by", table_name="employees_type")
    op.drop_index("ix_employees_type_name", table_name="employees_type")
    op.drop_table("employees_type")
