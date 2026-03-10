from pydantic import BaseModel, EmailStr
from typing import List, Optional
from datetime import datetime

class UserBase(BaseModel):
    username: str
    email: EmailStr

class UserCreate(UserBase):
    password: str

class UserLogin(BaseModel):
    username: str
    password: str

class TagSchema(BaseModel):
    id: int
    name: str
    category: Optional[str] = None
    
    class Config:
        from_attributes = True

class User(UserBase):
    id: int
    created_at: datetime
    interests: List[TagSchema] = [] 
    
    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None