# 导入相关配置
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine,async_sessionmaker
# 创建数据库引擎
DATABASE_URL="mysql+aiomysql://root:mysql123456@localhost:3306/news_app?charset=utf8mb4"
async_engine=create_async_engine(
    DATABASE_URL,
    echo=True,
    pool_size=10,
    max_overflow=20
)
# 创建异步会话工厂
AsyncSessionLocal=async_sessionmaker(
    bind=async_engine,
    class_=AsyncSession,
    expire_on_commit=False
)
# 设置依赖项
async def get_db():
    async with AsyncSessionLocal() as session:
        try:
            yield session
            await session.commit()
        except Exception as e:
            await session.rollback()
            raise
        finally:
            await session.close()