from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update
from sqlalchemy.sql import func
from models.news import(NewsList,Category)
from schemas.base import NewsItemBase
from utils.ORM_to_json import orm_to_dict
from cache.news_cache import (
    get_cache_categories,
    set_cache_categories,
    set_cache_news_list,
    get_cache_news_list,
    get_cache_news_details,
    set_cache_news_details
)
# 查询新闻分类
async def get_categories(db: AsyncSession):
    cache_category=await get_cache_categories()
    if cache_category:
        return cache_category
    stmt = select(Category)
    result = await db.execute(stmt)
    categories= result.scalars().all()
    if categories:
        # 把ORM对象提前转换成字典
        categories = [
            {
                "id": cate.id,
                "name": cate.name,
                "sort_order": cate.sort_order
            }
            for cate in categories
        ]
        await set_cache_categories(categories)
    return categories
# 查询新闻列表
async def get_news_list(
        db: AsyncSession,
        category_id: int,
        skip: int = 0,
        limit: int = 10
):
    page=skip//limit+1
    cache_list=await get_cache_news_list(category_id,page,limit)
    if cache_list:
        return [NewsList(**item)for item in cache_list]
    result = await db.execute(
        select(NewsList)
        .where(NewsList.category_id == category_id)
        .offset(skip)
        .limit(limit)
    )
    result= result.scalars().all()
    if result:
        data = [NewsItemBase.model_validate(item).
                model_dump(mode='json',by_alias=False) for item in result]
        await set_cache_news_list(category_id, page, limit, data, expire=8900)
    return result


# 查询新闻总量
async def get_news_count(db: AsyncSession, category_id: int):
    stmt = (select(func.count(NewsList.id)).
            where(NewsList.category_id == category_id))
    result = await db.execute(stmt)
    return result.scalar_one()


# 查询新闻详情
async def get_news_content(db: AsyncSession, news_id: int):
    cache_details=await get_cache_news_details(news_id)
    if cache_details:
        return cache_details
    result = await db.execute(select(NewsList).where(NewsList.id == news_id))
    result= result.scalar_one_or_none()
    if result:
        data=orm_to_dict(result)
        await set_cache_news_details(news_id, data)
    return result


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