from sqlalchemy import CheckConstraint, Integer, String, UniqueConstraint, text
from sqlalchemy.orm import Mapped, mapped_column
from app.database import Base


class Lab(Base):
    __tablename__ = "labs"
    __table_args__ = (
        UniqueConstraint("name", name="uq_lab_name"),
        CheckConstraint("capacity >= 0", name="ck_lab_capacity"),
        CheckConstraint("status IN (0, 1)", name="ck_lab_status"),
        {"comment": "实验室信息"},
    )
    name: Mapped[str] = mapped_column(String(50), comment="名称")
    description: Mapped[str | None] = mapped_column(String(500), comment="简介")
    img: Mapped[str | None] = mapped_column(String(255), comment="封面")
    location: Mapped[str] = mapped_column(String(100), comment="位置")
    capacity: Mapped[int] = mapped_column(
        Integer, default=0, server_default=text("0"), comment="容量"
    )
    open_time: Mapped[str] = mapped_column(String(20), comment="开放开始时间")
    close_time: Mapped[str] = mapped_column(String(20), comment="开放结束时间")
    status: Mapped[int] = mapped_column(
        Integer, default=1, server_default=text("1"), comment="状态,0-关闭,1-开放"
    )
