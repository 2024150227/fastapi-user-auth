from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update
from sqlalchemy.sql import func
from models.news import(NewsList,Category)
# 查询新闻分类
async def get_categories(db: AsyncSession):
    stmt = select(Category)
    result = await db.execute(stmt)
    categories= result.scalars().all()
    return categories
# 查询新闻列表
async def get_news_list(
        db: AsyncSession,
        category_id: int,
        skip: int = 0,
        limit: int = 10
):
    result = await db.execute(
        select(NewsList)
        .where(NewsList.category_id == category_id)
        .offset(skip)
        .limit(limit)
    )
    return result.scalars().all()


# 查询新闻总量（已修复！空数据不崩溃）
async def get_news_count(db: AsyncSession, category_id: int):
    stmt = select(func.count(NewsList.id)).where(NewsList.category_id == category_id)
    result = await db.execute(stmt)
    return result.scalar_one()


# 查询新闻详情
async def get_news_content(db: AsyncSession, news_id: int):
    result = await db.execute(select(NewsList).where(NewsList.id == news_id))
    return result.scalar_one_or_none()


# 增加浏览量
async def add_news_views(db: AsyncSession,news_id: int):
    stmt = update(NewsList).where(NewsList.id == news_id).values(views=NewsList.views + 1)
    result = await db.execute(stmt)
    # 提交，更新数据
    await db.commit()
    return result.rowcount > 0


# 查询同类其他新闻（格式完美）
async def get_related_news(
        db: AsyncSession,
        news_id: int,
        category_id: int,
        limit: int = 10
):
    # 挑选出来以后，按照降序排列
    stmt = select(NewsList).where(
        NewsList.category_id == category_id,
        NewsList.id != news_id
    ).order_by(NewsList.views.desc()).limit(limit)

    result = await db.execute(stmt)
    related_news = result.scalars().all()

    return [{
        "id": item.id,
        "title": item.title,
        "content": item.content,
        "views": item.views,
        "publishTime": item.publish_time,
        "categoryId": item.category_id,
        "author": item.author,
    } for item in related_news]