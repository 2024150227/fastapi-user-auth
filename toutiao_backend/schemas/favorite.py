from pydantic import BaseModel, Field, ConfigDict
from datetime import  datetime
from schemas.base import NewsItemBase
class FavoriteAddRequest(BaseModel):
    news_id: int = Field(..., alias="newsId")
class FavoriteDeleteRequest(BaseModel):
    news_id: int = Field(..., alias="newsId")
class FavoriteCheckResponse(BaseModel):
    is_favorite: bool = Field(..., alias="isFavorite")
# 收藏详情响应模型（序列化ORM对象）
class FavoriteResponse(BaseModel):
    id: int
    user_id: int
    news_id: int
    created_at: datetime
    model_config = {
        "populate_by_name": True,
        "from_attributes": True  # 关键：支持从ORM对象读取属性
    }
class FavoriteNewsResponse(NewsItemBase):
    favorite_id: int=Field(alias="favoriteId")
    favorite_time: datetime=Field(alias="favoriteTime")
    model_config = ConfigDict(populate_by_name=True, from_attributes=True)
class FavoriteListResponse(BaseModel):
    list: list[FavoriteNewsResponse]
    has_more: bool = Field(..., alias="hasMore")
    total: int
    # populate_by_name兼容别名，也就是允许前端访问别名，from_attributes允许从ORM中获取对象
    model_config=ConfigDict(populate_by_name=True,from_attributes=True)