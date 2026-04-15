from fastapi import APIRouter, Query, Depends, HTTPException,status
from sqlalchemy.ext.asyncio import AsyncSession
from config.db_config import get_db
from models.user import User
from schemas.favorite import FavoriteCheckResponse, FavoriteAddRequest,FavoriteListResponse
from utils.auth import get_user_current
from utils.response import success_response
from crud.favorite import is_check, add_news_favorite, remove, get_favorite_list,clear_favorite_list
router = APIRouter(prefix="/api/favorite", tags=["favorite"])
@router.get("/check")
async def check_favorite(
        news_id: int = Query(..., alias="newsId"),
        user: User = Depends(get_user_current),
        db: AsyncSession = Depends(get_db)
):
    is_favorite = await is_check(db, user.id, news_id)
    return success_response(message="检查收藏状态成功", data=FavoriteCheckResponse(isFavorite=is_favorite))


@router.post("/add")
async def add_favorite(
        data: FavoriteAddRequest,
        user: User = Depends(get_user_current),
        db: AsyncSession = Depends(get_db)
):
    result = await add_news_favorite(db, user.id, data.news_id)
    return success_response(message="添加收藏成功", data=result)

# 取消收藏
@router.delete("/remove")
async def remove_favorite(
        news_id: int = Query(..., alias="newsId"),
        db: AsyncSession = Depends(get_db),
        user: User = Depends(get_user_current)
):
    result = await remove(db, user.id, news_id)
    if not result:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="删除操作失败")
    return success_response(message="删除收藏成功")
# 获取收藏列表:1、获取收藏总量->连表查询->分页查询->返回给前端
@router.get("/list")
async def list_favorite(
        db: AsyncSession = Depends(get_db),
        page: int = 1,
        per_page: int = 10,
        user: User = Depends(get_user_current)
):
    total,rows=await get_favorite_list(db, user.id, page, per_page)
    favorite_list=[
        {**news.__dict__,
         "favorite_time":favorite_time,
         "favorite_id":favorite_id}
        for news,favorite_time,favorite_id in rows]
    has_more=total>page*per_page
    return success_response(message="收藏列表", data=FavoriteListResponse(list=favorite_list, total=total,hasMore=has_more))
# 清空收藏列表
@router.delete("/clear")
async def clear_favorite(db: AsyncSession = Depends(get_db),user: User = Depends(get_user_current)):
    result = await clear_favorite_list(db, user.id)
    if result<0:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="清空操作失败")
    return success_response(message=f'清空了{result}条记录')
