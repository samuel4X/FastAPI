from fastapi import FastAPI
from app.books.routes import  books_router
from app.auth.routes import auth_router
app = FastAPI(
    title="Book API",
)


app.include_router(books_router, prefix="/v1", tags=["books_v1"])
app.include_router(auth_router, prefix="/v1", tags=["auth_v1"])
