from datetime import datetime
from sqlalchemy import UniqueConstraint, Index, Integer, ForeignKey, DateTime
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

# 导入用户和新闻模型
from models.user import User
from models.news import NewsList
class Base(DeclarativeBase):
    pass


class Favorite(Base):
    """收藏表 ORM 模型"""
    __tablename__ = "favorite"

    # 联合唯一约束 + 索引
    __table_args__ = (
        UniqueConstraint("user_id", "news_id", name="user_news_unique"),
        Index("fk_favorite_user_idx", "user_id"),
        Index("fk_favorite_news_idx", "news_id"),
    )

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True,
        comment="收藏ID"
    )

    user_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey(User.id),
        nullable=False,
        comment="用户ID"
    )

    news_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey(NewsList.id),
        nullable=False,
        comment="新闻ID"
    )

    # 🔥 这里修复了！default=datetime 改为 default=datetime.utcnow
    # default=datetime.utcnow，意思是插入数据时，自动获取当前的时间
    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,  # 必须是函数引用，不能是datetime类
        nullable=False,
        comment="收藏时间"
    )
    # 当我打印Favorite时，输出<Favorite(id={self.id}, user_id={self.user_id}, news_id={self.news_id})>
    def __repr__(self):
        return f"<Favorite(id={self.id}, user_id={self.user_id}, news_id={self.news_id})>"