"""Create the initial agricultural domain tables.

Revision ID: 0001_initial_domain
Revises:
Create Date: 2026-12-26
"""

from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

revision: str = "0001_initial_domain"
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "farmers",
        sa.Column("farmer_id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("first_name", sa.String(length=100), nullable=False),
        sa.Column("last_name", sa.String(length=100), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
    )

    op.create_table(
        "farms",
        sa.Column("farm_id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("farmer_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("farm_name", sa.String(length=150), nullable=False),
        sa.Column("district", sa.String(length=100), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(["farmer_id"], ["farmers.farmer_id"], ondelete="RESTRICT"),
    )
    op.create_index("ix_farms_farmer_id", "farms", ["farmer_id"])

    op.create_table(
        "crops",
        sa.Column("crop_id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("farm_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("crop_name", sa.String(length=100), nullable=False),
        sa.Column("season", sa.String(length=100), nullable=False),
        sa.Column("planting_date", sa.Date(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(["farm_id"], ["farms.farm_id"], ondelete="RESTRICT"),
    )
    op.create_index("ix_crops_farm_id", "crops", ["farm_id"])

    op.create_table(
        "observations",
        sa.Column("observation_id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("crop_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("observation_date", sa.Date(), nullable=False),
        sa.Column("observation_type", sa.String(length=100), nullable=False),
        sa.Column("notes", sa.String(length=2000), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(["crop_id"], ["crops.crop_id"], ondelete="RESTRICT"),
    )
    op.create_index("ix_observations_crop_id", "observations", ["crop_id"])


def downgrade() -> None:
    op.drop_index("ix_observations_crop_id", table_name="observations")
    op.drop_table("observations")
    op.drop_index("ix_crops_farm_id", table_name="crops")
    op.drop_table("crops")
    op.drop_index("ix_farms_farmer_id", table_name="farms")
    op.drop_table("farms")
    op.drop_table("farmers")
