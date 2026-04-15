from sqlalchemy.ext.asyncio import AsyncSession
from crud.user import get_user_by_token
from config.db_config import get_db
from fastapi import HTTPException,Depends,status,Header
# 聪请求体获取Token,验证是否登录
async def get_user_current(
        authorization:str=Header(...,alias="Authorization"),
        db: AsyncSession=Depends(get_db)
):
    token = authorization.replace('Bearer ', '').strip()
    user = await get_user_by_token(db,token)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="无效的令牌，或者令牌已经过期")
    return user