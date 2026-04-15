from fastapi import FastAPI
from routers import news,user,favorite,history
from fastapi.middleware.cors import CORSMiddleware
from utils.exception_hander import exception_handler
app=FastAPI()
exception_handler(app)
# 解决跨域问题
origins=["http://localhost:5173"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    # 允许携带cookie
    allow_credentials=True,
    # 允许的请求方法
    allow_methods=["*"],
    # 允许的请求头
    allow_headers=["*"],
)
# 根路由，无实际作用
@app.get("/")
async def root():
    return {"msg":"Hello World"}
# 注册路由
app.include_router(news.router)
app.include_router(user.router)
app.include_router(favorite.router)
app.include_router(history.router)