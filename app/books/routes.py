from uuid import UUID
from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from app.books.schema import BookCreate, BookList, BookUpdate
from app.books.service import get_book_service, get_books_services, create_book_service, update_book_service, delete_book_service
from app.db.dependencies import get_db_session
from app.auth.security import get_current_user

books_router = APIRouter(prefix="/books")

xd = get_current_user

@books_router.get("/", response_model=List[BookList]) 
async def list_books(db: AsyncSession = Depends(get_db_session), security= Depends(xd)):
    books = await get_books_services(db)
    return books

@books_router.get("/{book_uuid}", response_model=BookList )
async def list_book(book_uuid: UUID, db: AsyncSession = Depends(get_db_session)):
    book = await get_book_service(db, book_uuid)
    return book

@books_router.post("/", response_model=BookCreate, status_code=status.HTTP_201_CREATED)
async def create_book(book: BookCreate, db: AsyncSession = Depends(get_db_session)):
    new_book = await create_book_service(db=db, book=book)
    return new_book

@books_router.put("/{book_uuid}", response_model=BookUpdate)
async def update_book(book_uuid: UUID, updated_book: BookUpdate, db: AsyncSession = Depends(get_db_session)):
    book = await update_book_service(db=db, book_uuid=book_uuid, updated_book=updated_book)
    return book

@books_router.delete("/{book_uuid}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(book_uuid: UUID, db: AsyncSession = Depends(get_db_session)):
    book = await delete_book_service(db=db, book_uuid=book_uuid)