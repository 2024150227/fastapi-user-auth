from pydantic import BaseModel, Field,ConfigDict
from typing import Optional

class UserRequest(BaseModel):
    username: str
    password: str
#基础类型
class UserInfoBase(BaseModel):
    nickname: Optional[str]=Field(None,max_length=50,description='昵称')
    avatar: Optional[str]=Field(None,max_length=255,description='头像URL')
    gender: Optional[str]=Field(None,max_length=10,description='性别')
    bio: Optional[str]=Field(None,max_length=500,description="个人简介")
# 用户信息类
class UserInfoResponse(UserInfoBase):
    id: int
    username: str
    model_config = ConfigDict(
        populate_by_name=True,  # 允许别名访问
        from_attributes=True,  # 允许访问ORM对象
    )
# 自动的回复
class UserAuthResponse(BaseModel):
    token: str
    user_info:UserInfoResponse=Field(...,alias='userInfo')
    # 模型类配置
    model_config=ConfigDict(
        populate_by_name=True,#允许别名访问
        from_attributes=True,#允许访问ORM对象
    )
class UserUpdateRequest(BaseModel):
    # 所有字段都是【可选】，可以不传
    nickname: Optional[str] = None
    avatar: Optional[str] = None
    gender: Optional[str] = None
    bio: Optional[str] = None
    phone: Optional[str] = None
    # 必须加这个，让 Pydantic 兼容数据库对象
    model_config = {"from_attributes": True}
class UserUpdatePasswordRequest(BaseModel):
    old_password: str=Field(...,description="旧密码",alias='oldPassword')
    new_password: str=Field(...,description="新密码",min_length=6,alias="newPassword")