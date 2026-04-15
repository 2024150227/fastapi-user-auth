# 定义模型类,先导包
from datetime import datetime
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import DateTime, Integer, String, ForeignKey, Text, Index

# 基类
class Base(DeclarativeBase):
    __abstract__ = True  # 必须加双下划线！！！修复点1

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.now,
        comment="创建时间"
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.now,
        onupdate=datetime.now,
        comment="更新时间"
    )

# 新闻分类表
class Category(Base):
    __tablename__ = "news_category"
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True,
        comment="分类序号"
    )
    name: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        comment="分类名称"
    )
    sort_order: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        comment="排序",
        default=0
    )

    def __repr__(self):
        return f"<Category(id={self.id}, name={self.name}, sort_order={self.sort_order})>"

# 具体新闻表
class NewsList(Base):
    __tablename__ = "news"
    # 设置快速索引，使得查询更快
    __table_args__ = (
        Index('fk_news_category_idx', "category_id"),
        Index("idx_publish_time", "publish_time"),  # 修复点2
    )

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True,
        comment="新闻ID"
    )
    title: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
        comment="标题"
    )
    description: Mapped[str] = mapped_column(
        String(255),
        comment="描述"
    )
    content: Mapped[str] = mapped_column(
        Text,
        nullable=False,
        comment="内容"
    )
    image: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
        comment="图像"
    )
    author: Mapped[str] = mapped_column(
        String(10),
        nullable=False,
        comment="作者"
    )
    category_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("news_category.id"),  # 修复点3：外键必须写表名.id
        nullable=False,
        comment="分类ID"
    )
    views: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0,  # 修复点4：给默认值，否则插入报错
        comment="浏览量"
    )
    publish_time: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        default=datetime.now,
        comment="发布时间"
    )