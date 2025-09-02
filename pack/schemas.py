from pydantic import BaseModel
from typing import Optional

class Token(BaseModel):
    access_token : str
    token_type : str

class TokenData(BaseModel):
    username : Optional[str] = None

class Blog(BaseModel):
    title : str
    content : str

class BlogResponse(Blog):
    title : str
    content : str

    class Config:
        from_attributes = True

class GetAllBlogReponse(Blog):
    username : str
    title : str
    content : str

    class Config:
        from_attributes = True

class User(BaseModel):
    username : str
    password : str
    email : str

class UserResponse(BaseModel):
    username : str
    email : str

    class Config:
        from_attributes = True
        





