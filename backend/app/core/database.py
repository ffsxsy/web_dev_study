"""数据库连接配置 - SQLAlchemy异步数据库连接"""

from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase

from app.core.config import settings

# 创建异步数据库引擎
engine = create_async_engine(
    settings.DATABASE_URL,
    echo=settings.DEBUG,
)

# 创建异步会话工厂
AsyncSessionLocal = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autocommit=False,
    autoflush=False,
)


# 数据库模型基类
class Base(DeclarativeBase):
    """SQLAlchemy模型基类"""
    pass


# 依赖注入：获取数据库会话
async def get_db() -> AsyncSession:
    """
    获取数据库会话的依赖注入函数
    
    Yields:
        AsyncSession: 数据库会话
    """
    async with AsyncSessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()

