from sqlalchemy import ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base


class OnboardingProfile(Base):
    __tablename__ = "onboarding_profiles"

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        primary_key=True,
        unique=True,
    )
    focus_flags: Mapped[str] = mapped_column(Text, default="{}")
    wake_target_time: Mapped[str] = mapped_column(String)
    risky_hours: Mapped[str] = mapped_column(Text, default="{}")
    weekly_energy: Mapped[str] = mapped_column(String)
    disliked_tone: Mapped[str] = mapped_column(Text, default="[]")

    user = relationship("User", back_populates="onboarding_profile")
