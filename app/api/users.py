from fastapi import APIRouter
from fastapi.params import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.schemas.users import UserCreate

router = APIRouter(prefix="/users", tags=["users"])

@router.get("/list")
def get_users(db: AsyncSession = Depends(get_db)):
    return []

@router.post("/")
def create_user(data: UserCreate, db: AsyncSession = Depends(get_db)):
    return data