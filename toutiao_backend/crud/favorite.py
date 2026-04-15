from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select,delete,func
from models.favorite import Favorite
from models.news import NewsList
async def is_check(db: AsyncSession, user_id: int, news_id: int) -> bool:
    stmt = select(Favorite).where(
        Favorite.user_id == user_id,
        Favorite.news_id == news_id
    )
    result = await db.execute(stmt)
    return result.scalar_one_or_none() is not None

async def add_news_favorite(
        db: AsyncSession,
        user_id: int,
        news_id: int
):
    favorite = Favorite(user_id=user_id, news_id=news_id)
    db.add(favorite)
    await db.commit()
    await db.refresh(favorite)
    return favorite

# 取消收藏
async def remove(db: AsyncSession, user_id: int, news_id: int):
    stmt=delete(Favorite).where(
        Favorite.user_id == user_id,
        Favorite.news_id == news_id
    )
    result = await db.execute(stmt)
    await db.commit()
    return result.rowcount>0
# 获取收藏列表
async def get_favorite_list(
        db: AsyncSession,
        user_id: int,
        page: int,
        per_page: int
):
    # 获取新闻总量
    stmt = select(func.count()).where(NewsList.id == user_id)
    result = await db.execute(stmt)
    total = result.scalar_one()
    # 连表查询,查找收藏的新闻的id，收藏时间，新闻对象
    pages = (page - 1) * per_page
    result= (select(NewsList,
            Favorite.created_at.label("favorite_time"), Favorite.id.label("favorite_id")).
     join(Favorite, Favorite.news_id == NewsList.id).
     where(Favorite.user_id == user_id).
     order_by(Favorite.created_at.desc()).
     offset(pages).
     limit(per_page)
     )
    rows=await db.execute(result)
    return total, rows.scalars().all()
# 清空收藏列表
async def clear_favorite_list(db: AsyncSession, user_id: int):
    stmt = delete(Favorite).where(Favorite.id == user_id)
    result = await db.execute(stmt)
    await db.commit()
    return result.rowcount or 0