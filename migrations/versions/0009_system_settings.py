"""Create system_settings table.

Revision ID: 0009
Revises: 0008
Create Date: 2026-12-28
"""

from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

revision: str = "0009"
down_revision: Union[str, None] = "0008"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    bind = op.get_bind()
    inspector = sa.inspect(bind)
    existing_tables = set(inspector.get_table_names())

    if "system_settings" not in existing_tables:
        op.create_table(
            "system_settings",
            sa.Column(
                "id",
                postgresql.UUID(as_uuid=True),
                server_default=sa.text("gen_random_uuid()"),
                nullable=False,
            ),
            sa.Column("company_code", sa.String(length=64), nullable=True),
            sa.Column(
                "system_name",
                sa.String(length=150),
                server_default=sa.text("'KhmerOneDigital'"),
                nullable=False,
            ),
            sa.Column("support_email", sa.String(length=191), nullable=True),
            sa.Column("support_phone", sa.String(length=50), nullable=True),
            sa.Column(
                "time_zone",
                sa.String(length=64),
                server_default=sa.text("'Asia/Phnom_Penh'"),
                nullable=False,
            ),
            sa.Column(
                "date_format",
                sa.String(length=32),
                server_default=sa.text("'DD/MM/YYYY'"),
                nullable=False,
            ),
            sa.Column(
                "time_format",
                sa.String(length=16),
                server_default=sa.text("'24h'"),
                nullable=False,
            ),
            sa.Column(
                "number_format",
                sa.String(length=32),
                server_default=sa.text("'1,234.56'"),
                nullable=False,
            ),
            sa.Column(
                "currency",
                sa.String(length=16),
                server_default=sa.text("'USD'"),
                nullable=False,
            ),
            sa.Column(
                "week_starts_on",
                sa.String(length=16),
                server_default=sa.text("'monday'"),
                nullable=False,
            ),
            sa.Column("logo_url", sa.String(length=500), nullable=True),
            sa.Column("favicon_url", sa.String(length=500), nullable=True),
            sa.Column("sign_in_bg_url", sa.String(length=500), nullable=True),
            sa.Column(
                "primary_color",
                sa.String(length=16),
                server_default=sa.text("'#2563EB'"),
                nullable=False,
            ),
            sa.Column("email_footer", sa.String(length=500), nullable=True),
            sa.Column("create_by", postgresql.UUID(as_uuid=True), nullable=True),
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
            sa.PrimaryKeyConstraint("id"),
        )
        op.create_index(
            "ix_system_settings_company_code",
            "system_settings",
            ["company_code"],
            unique=True,
        )
        op.create_index(
            "ix_system_settings_create_by",
            "system_settings",
            ["create_by"],
            unique=False,
        )


def downgrade() -> None:
    op.drop_index("ix_system_settings_create_by", table_name="system_settings")
    op.drop_index("ix_system_settings_company_code", table_name="system_settings")
    op.drop_table("system_settings")
