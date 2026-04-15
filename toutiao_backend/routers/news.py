from fastapi import APIRouter,Query,HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends
from config.db_config import get_db
from crud.news import (
    get_news_count,
    get_news_content,
    add_news_views,
    get_related_news
)
from crud.news_cache import get_categories,get_news_list
# 模块化路由
router=APIRouter(tags=['news'],prefix="/api/news")
# 分类的路由
@router.get("/categories")
async def get_category(db:AsyncSession=Depends(get_db)):
    categories=await get_categories(db)

    return {
        "code":200,
        "message":"success",
        "data":categories
    }
# 获取新闻列表
@router.get("/list")
async def get_news_lists(
        category_id: int = Query(..., alias="categoryId"),
        page: int = Query(..., ge=1),
        page_size: int = Query(..., le=100, alias="pageSize"),
        db: AsyncSession = Depends(get_db)
        # 对齐前端参数名 pageSize
):
    offset = (page - 1) * page_size
    lists = await get_news_list(db, category_id, offset, page_size)
    total =await get_news_count(db, category_id)
    has_more=(offset+len(lists))<total
    return {
        "code":200,
        "message":"success",
        "data":{
            "list":lists,
            "total":total,
            "hasMore":has_more
        }
    }
# 获取新闻的详情页面
@router.get('/detail')
async def get_news_detail(
    news_id: int = Query(..., alias="id"),
    db: AsyncSession = Depends(get_db)
):
    news_detail = await get_news_content(db,news_id)
    if not news_detail:
        raise HTTPException(status_code=404, detail="新闻不存在")
    view_res=await add_news_views(db,news_detail.id)
    if not view_res:
        raise HTTPException(status_code=404, detail="新闻不存在")
    related_news = await get_related_news(db, news_detail.id, news_detail.category_id)
    return {
        "code": 200,
        "message": "success",
        "data": {
        "id": news_detail.id,
        "title": news_detail.title,
        "content": news_detail.content,
        "image": news_detail.image,
        "author": news_detail.author,
        "publishTime": news_detail.publish_time,
        "categoryId": news_detail.category_id,
        "views": news_detail.views,
        "relatedNews": related_news
        }
    }
