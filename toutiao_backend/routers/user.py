from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from starlette import status
from models.user import User
from schemas.user import UserRequest, UserAuthResponse, UserInfoResponse, UserUpdateRequest,UserUpdatePasswordRequest
from config.db_config import get_db
from crud.user import (
    get_user_by_username,
    create_user,
    create_token,
    update_user,
    authenticate_user,
    change_password
)
from utils.response import success_response
from utils.auth import get_user_current

router = APIRouter(prefix="/api/user", tags=["users"])


@router.post("/register")
async def register(
        user_data: UserRequest,
        db: AsyncSession = Depends(get_db)
):  # 用户信息 和 db
    # 注册逻辑：验证用户是否存在 -> 创建用户 → 生成 Token  → 响应结果
    existing_user = await get_user_by_username(db, user_data.username)
    if existing_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="用户已存在")
    user = await create_user(db, user_data)
    token = await create_token(db, user.id)
    response_data = UserAuthResponse(token=token, userInfo=UserInfoResponse.model_validate(user))
    return success_response(message="注册成功", data=response_data)


@router.post("/login")
async def login(
        user_data: UserRequest,
        db: AsyncSession = Depends(get_db)
):
    # 登录逻辑：验证用户是否存在 -> 验证密码 -> 生成 Token  → 响应结果
    user = await authenticate_user(db, user_data.username, user_data.password)#看用户是否存在
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="用户名或密码错误")
    token = await create_token(db, user.id)
    response_data = UserAuthResponse(token=token, userInfo=UserInfoResponse.model_validate(user))
    return success_response(message="登录成功啦", data=response_data)


# 查Token查用户 → 封装crud → 功能整合成一个工具函数 → 路由导入使用: 依赖注入
@router.get("/info")
async def get_user_info(user: User = Depends(get_user_current)):
    return success_response(message="获取用户信息成功", data=UserInfoResponse.model_validate(user))


# 修改用户信息：验证Token → 更新（用户输入数据 put 提交 → 请求体参数 → 定义Pydantic模型类） → 响应结果
# 参数：用户输入的 + 验证Token的 + db（调用更新的方法）
@router.put("/update")
async def update_user_info(
        user_data: UserUpdateRequest,
        user: User = Depends(get_user_current),
        db: AsyncSession = Depends(get_db)
):
    user = await update_user(db, user.username, user_data)
    return success_response(message="更新用户信息成功", data=UserInfoResponse.model_validate(user))
@router.put("/password")
async def change_user_password(
        password_data:UserUpdatePasswordRequest,
        user: User = Depends(get_user_current),
        db: AsyncSession = Depends(get_db)
):
    res_change_pwd=await change_password(
    db,
    user,
    password_data.old_password,
    password_data.new_password
    )
    if not res_change_pwd:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="用户密码错误")
    return success_response(message="用户密码更改成功")