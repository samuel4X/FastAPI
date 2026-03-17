from uuid import UUID
from app.books.schema import BookCreate, BookUpdate
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.books.models import Book

async def get_book(db: AsyncSession, book_uuid: UUID) -> Book:
    result = await db.execute(select(Book).where(Book.uuid == book_uuid))
    book = result.scalar_one_or_none()
    return book

async def get_books(db: AsyncSession) -> list[Book]:
    result = await db.execute(select(Book))
    books = result.scalars().all()
    return books 

async def create_book(db: AsyncSession, book: BookCreate) -> Book:
    new_book = Book(**book.model_dump())
    db.add(new_book)
    await db.commit()
    await db.refresh(new_book)
    return new_book

async def update_book(db: AsyncSession, book_uuid:UUID, updated_book: BookUpdate) -> Book:
    actual_book = select(Book).where(Book.uuid == book_uuid)
    current_book = (await db.execute(actual_book)).scalar_one_or_none()

    if current_book is None:
        return None
    
    updated_data = updated_book.model_dump(exclude_unset=True)

    for key, value in updated_data.items():
        setattr(current_book, key, value)
    
    await db.commit()
    await db.refresh(current_book)
    return current_book

async def delete_book(db: AsyncSession, book:Book) -> None:
    await db.delete(book)
    await db.commit()