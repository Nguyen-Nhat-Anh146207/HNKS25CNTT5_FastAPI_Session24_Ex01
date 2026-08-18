from fastapi import FastAPI

from database import Base, engine

from routers import auth_router, user_router

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(auth_router)
app.include_router(user_router)


@app.get("/health")
def health():
    return {
        "message": "Kết nối thành công"
    }
