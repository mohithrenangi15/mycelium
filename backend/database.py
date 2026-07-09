import os
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase

# Default to a local SQLite async database for development if POSTGRES_PRISMA_URL is missing
# When deploying to Render/Railway, you will supply a real PostgreSQL connection string
DATABASE_URL = os.getenv(
    "DATABASE_URL", 
    # Updated for your Mac Homebrew setup: no user/password needed locally
    "postgresql+asyncpg://localhost/ecosystem_engine"
).replace("postgresql://", "postgresql+asyncpg://")

# Create the async database engine
engine = create_async_engine(DATABASE_URL, echo=False, future=True)

# Create a session factory for generating transient database sessions
AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False
)

# Declarative base class that our models will inherit from
class Base(DeclarativeBase):
    pass

# Dependency injection helper to acquire db sessions inside FastAPI routes cleanly
async def get_db():
    async with AsyncSessionLocal() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()