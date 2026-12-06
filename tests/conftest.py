import pytest
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.pool import NullPool

from app.core.config import settings
from app.database.db_models import Base
import app.utils.unitofwork as UOW

engine_test = create_async_engine(settings.TEST_DATABASE_URL, poolclass=NullPool)
async_session_maker = async_sessionmaker(
    engine_test, class_=AsyncSession, expire_on_commit=False
)

def override_get_session():
    print("CONNECTED DATABASE:")
    return async_sessionmaker(bind=engine_test, expire_on_commit=False, class_=AsyncSession)

UOW.get_session = override_get_session

@pytest.fixture(autouse=True, scope="session")
async def prepare_database():
    async with engine_test.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    async with engine_test.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)