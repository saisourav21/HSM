"""Create hospitals, users and memberships.

Revision ID: 0001_phase1_identity
Revises:
"""
from alembic import op
import sqlalchemy as sa

revision = "0001_phase1_identity"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table("hospitals", sa.Column("id", sa.Uuid(), nullable=False), sa.Column("name", sa.String(160), nullable=False), sa.PrimaryKeyConstraint("id"))
    op.create_table(
        "users",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column("email", sa.String(320), nullable=False),
        sa.Column("full_name", sa.String(160), nullable=False),
        sa.Column("password_hash", sa.String(255), nullable=False),
        sa.Column("is_active", sa.Boolean(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index("ix_users_email", "users", ["email"], unique=True)
    op.create_table(
        "hospital_memberships",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column("hospital_id", sa.Uuid(), nullable=False),
        sa.Column("user_id", sa.Uuid(), nullable=False),
        sa.Column("role", sa.String(24), nullable=False),
        sa.ForeignKeyConstraint(["hospital_id"], ["hospitals.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["user_id"], ["users.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("hospital_id", "user_id", name="uq_membership_hospital_user"),
        sa.UniqueConstraint("user_id", name="uq_membership_user_single_hospital"),
    )
    op.create_index("ix_hospital_memberships_hospital_id", "hospital_memberships", ["hospital_id"])
    op.create_index("ix_hospital_memberships_user_id", "hospital_memberships", ["user_id"])


def downgrade() -> None:
    op.drop_index("ix_hospital_memberships_user_id", table_name="hospital_memberships")
    op.drop_index("ix_hospital_memberships_hospital_id", table_name="hospital_memberships")
    op.drop_table("hospital_memberships")
    op.drop_index("ix_users_email", table_name="users")
    op.drop_table("users")
    op.drop_table("hospitals")
