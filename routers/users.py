from fastapi import APIRouter, HTTPException
from schemas import UserCreate, UserUpdate, UserPatch
from data import users

router = APIRouter()

@router.get("/users")
def get_users():
    return users