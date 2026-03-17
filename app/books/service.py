from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import UUID

from app.books.repository import get_book, get_books,  create_book, update_book, delete_book
from app.books.schema import BookCreate, BookUpdate


async def get_book_service(db: AsyncSession, book_uuid:UUID):
    book = await get_book(db, book_uuid)
    if book is None:
        raise HTTPException(status_code=404,detail="Book not found")
    return book

async def get_books_services(db: AsyncSession):
    books = await get_books(db)
    if not books:
        raise HTTPException(status_code=404, detail="Not Books found" )
    return books

async def create_book_service(db: AsyncSession, book: BookCreate):
    new_book = await create_book(book=book, db=db)
    if new_book is None:
        raise HTTPException(status_code=400, detail="Error creating book")
    return new_book

async def update_book_service(book_uuid:UUID, updated_book: BookUpdate, db: AsyncSession):
    book = await update_book(db=db,book_uuid=book_uuid, updated_book=updated_book)
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return book

async def delete_book_service(book_uuid:UUID, db: AsyncSession):
    book = await get_book_service(db=db, book_uuid=book_uuid)
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    
    await delete_book(db=db, book=book)
