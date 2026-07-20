from fastapi import APIRouter, HTTPException, BackgroundTasks
from src.utils.utils import get_all_users
from src.dtos.userSchema import UserResponse
from typing import List 

UserRoute = APIRouter()

@UserRoute.get("/", response_model=List[UserResponse])
def get_users():
    data = get_all_users()
    return data 
