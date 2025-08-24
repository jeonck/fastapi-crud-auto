from fastapi import FastAPI

from database import Base, engine
from routers import items

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="FastAPI CRUD API",
    description="A simple CRUD API built with FastAPI",
    version="1.0.0",
)

app.include_router(items.router)


@app.get("/")
def read_root():
    return {"message": "Welcome to FastAPI CRUD API"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}
