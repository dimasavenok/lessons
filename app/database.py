import os
from dotenv import load_dotenv
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker

load_dotenv()

DB_USER: str = os.getenv('POSTGRES_USER')
DB_PASSWORD: str = os.getenv('POSTGRES_PASSWORD')
DB_HOST: str = os.getenv('POSTGRES_HOST')
DB_PORT: int =int(os.getenv('POSTGRES_PORT'))
DB_NAME: str = os.getenv('POSTGRES_NAME')


db_url = f"postgresql+asyncpg://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"


engine = create_async_engine(db_url)
AsyncSessionLocal = async_sessionmaker(autocommit=False, autoflush=False, bind=engine)




async def get_db():
    async with AsyncSessionLocal() as session:
        yield session