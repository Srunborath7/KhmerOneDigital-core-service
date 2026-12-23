"""Create resign_types, resign_statuses, employee_types, and resigns tables.

Revision ID: 0008
Revises: 0007
Create Date: 2026-12-23
"""

from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

revision: str = "0008"
down_revision: Union[str, None] = "0007"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    bind = op.get_bind()
    inspector = sa.inspect(bind)
    existing_tables = set(inspector.get_table_names())

    if "resign_types" not in existing_tables:
        op.create_table(
            "resign_types",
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
                "company_code", "name", name="uq_resign_types_company_name"
            ),
        )
        op.create_index("ix_resign_types_name", "resign_types", ["name"], unique=False)
        op.create_index(
            "ix_resign_types_create_by", "resign_types", ["create_by"], unique=False
        )
        op.create_index(
            "ix_resign_types_company_code",
            "resign_types",
            ["company_code"],
            unique=False,
        )

    if "resign_statuses" not in existing_tables:
        op.create_table(
            "resign_statuses",
            sa.Column(
                "id",
                postgresql.UUID(as_uuid=True),
                server_default=sa.text("gen_random_uuid()"),
                nullable=False,
            ),
            sa.Column("name", sa.String(length=100), nullable=False),
            sa.Column("description", sa.String(length=255), nullable=True),
            sa.Column("color", sa.String(length=32), nullable=True),
            sa.Column(
                "is_default",
                sa.Boolean(),
                server_default=sa.text("false"),
                nullable=False,
            ),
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
                "company_code", "name", name="uq_resign_statuses_company_name"
            ),
        )
        op.create_index(
            "ix_resign_statuses_name", "resign_statuses", ["name"], unique=False
        )
        op.create_index(
            "ix_resign_statuses_create_by", "resign_statuses", ["create_by"], unique=False
        )
        op.create_index(
            "ix_resign_statuses_company_code",
            "resign_statuses",
            ["company_code"],
            unique=False,
        )

    if "employee_types" not in existing_tables:
        op.create_table(
            "employee_types",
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
                "company_code", "name", name="uq_employee_types_company_name"
            ),
        )
        op.create_index(
            "ix_employee_types_name", "employee_types", ["name"], unique=False
        )
        op.create_index(
            "ix_employee_types_create_by", "employee_types", ["create_by"], unique=False
        )
        op.create_index(
            "ix_employee_types_company_code",
            "employee_types",
            ["company_code"],
            unique=False,
        )
    if "resigns" not in existing_tables:
        op.create_table(
            "resigns",
            sa.Column(
                "id",
                postgresql.UUID(as_uuid=True),
                server_default=sa.text("gen_random_uuid()"),
                nullable=False,
            ),
            sa.Column("employee_id", postgresql.UUID(as_uuid=True), nullable=False),
            sa.Column("resign_type_id", postgresql.UUID(as_uuid=True), nullable=True),
            sa.Column("resign_status_id", postgresql.UUID(as_uuid=True), nullable=True),
            sa.Column("resign_date", sa.Date(), nullable=False),
            sa.Column("last_working_day", sa.Date(), nullable=False),
            sa.Column("notice_period_days", sa.Integer(), nullable=True),
            sa.Column("reason", sa.String(length=500), nullable=False),
            sa.Column("notes", sa.String(length=500), nullable=True),
            sa.Column(
                "blacklist",
                sa.Boolean(),
                server_default=sa.text("false"),
                nullable=False,
            ),
            sa.Column("blacklist_reason", sa.String(length=500), nullable=True),
            sa.Column(
                "handover_completed",
                sa.Boolean(),
                server_default=sa.text("false"),
                nullable=False,
            ),
            sa.Column(
                "exit_interview_completed",
                sa.Boolean(),
                server_default=sa.text("false"),
                nullable=False,
            ),
            sa.Column("reviewed_by", postgresql.UUID(as_uuid=True), nullable=True),
            sa.Column("reviewed_at", sa.DateTime(timezone=True), nullable=True),
            sa.Column("review_note", sa.String(length=500), nullable=True),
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
            sa.ForeignKeyConstraint(["employee_id"], ["employees.id"], ondelete="CASCADE"),
            sa.ForeignKeyConstraint(
                ["resign_type_id"], ["resign_types.id"], ondelete="SET NULL"
            ),
            sa.ForeignKeyConstraint(
                ["resign_status_id"], ["resign_statuses.id"], ondelete="SET NULL"
            ),
            sa.PrimaryKeyConstraint("id"),
        )
        op.create_index("ix_resigns_employee_id", "resigns", ["employee_id"], unique=False)
        op.create_index(
            "ix_resigns_resign_type_id", "resigns", ["resign_type_id"], unique=False
        )
        op.create_index(
            "ix_resigns_resign_status_id", "resigns", ["resign_status_id"], unique=False
        )
        op.create_index("ix_resigns_reviewed_by", "resigns", ["reviewed_by"], unique=False)
        op.create_index("ix_resigns_create_by", "resigns", ["create_by"], unique=False)
        op.create_index("ix_resigns_company_code", "resigns", ["company_code"], unique=False)
        op.create_index(
            "ix_resigns_company_status",
            "resigns",
            ["company_code", "resign_status_id"],
            unique=False,
        )
        op.create_index(
            "ix_resigns_employee_status",
            "resigns",
            ["employee_id", "resign_status_id"],
            unique=False,
        )


def downgrade() -> None:
    op.drop_index("ix_resigns_employee_status", table_name="resigns")
    op.drop_index("ix_resigns_company_status", table_name="resigns")
    op.drop_index("ix_resigns_company_code", table_name="resigns")
    op.drop_index("ix_resigns_create_by", table_name="resigns")
    op.drop_index("ix_resigns_reviewed_by", table_name="resigns")
    op.drop_index("ix_resigns_resign_status_id", table_name="resigns")
    op.drop_index("ix_resigns_resign_type_id", table_name="resigns")
    op.drop_index("ix_resigns_employee_id", table_name="resigns")
    op.drop_table("resigns")

    op.drop_index("ix_employee_types_company_code", table_name="employee_types")
    op.drop_index("ix_employee_types_create_by", table_name="employee_types")
    op.drop_index("ix_employee_types_name", table_name="employee_types")
    op.drop_table("employee_types")

    op.drop_index("ix_resign_statuses_company_code", table_name="resign_statuses")
    op.drop_index("ix_resign_statuses_create_by", table_name="resign_statuses")
    op.drop_index("ix_resign_statuses_name", table_name="resign_statuses")
    op.drop_table("resign_statuses")

    op.drop_index("ix_resign_types_company_code", table_name="resign_types")
    op.drop_index("ix_resign_types_create_by", table_name="resign_types")
    op.drop_index("ix_resign_types_name", table_name="resign_types")
    op.drop_table("resign_types")
