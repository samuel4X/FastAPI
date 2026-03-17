from typing import Optional
from pydantic import BaseModel

class BookList(BaseModel):
    title: str
    author:str
    published_year: int

class BookCreate(BaseModel):
    title: str
    author: str
    published_year: int | None = None

class BookUpdate(BaseModel):
    title: Optional[str] = None
    author: Optional[str] = None
    published_year: Optional[int] = None