from sqlalchemy import Boolean, Date, ForeignKey, String, Text, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base


class DailyLog(Base):
    __tablename__ = "daily_logs"
    __table_args__ = (UniqueConstraint("user_id", "date", name="uq_daily_logs_user_date"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    date: Mapped[Date] = mapped_column(Date)
    bed_time: Mapped[str | None] = mapped_column(String, nullable=True)
    wake_time: Mapped[str | None] = mapped_column(String, nullable=True)
    energy: Mapped[str | None] = mapped_column(String, nullable=True)
    late_night: Mapped[bool] = mapped_column(Boolean, default=False)
    sns_binge: Mapped[bool] = mapped_column(Boolean, default=False)
    exercise_done: Mapped[bool] = mapped_column(Boolean, default=False)
    self_blame_level: Mapped[str | None] = mapped_column(String, nullable=True)
    note: Mapped[str | None] = mapped_column(Text, nullable=True)

    user = relationship("User", back_populates="daily_logs")
