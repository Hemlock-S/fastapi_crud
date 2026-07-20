from pydantic import BaseModel, EmailStr

class UserResponse(BaseModel):
    name: str 
    email: EmailStr