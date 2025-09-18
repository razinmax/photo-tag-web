from fastapi import FastAPI
from app.db import Base, engine
from app.routes import users

# создать таблицы
Base.metadata.create_all(bind=engine)

app = FastAPI(title="PhotoTag API")

# роуты
app.include_router(users.router)

@app.get("/")
def root():
    return {"message": "PhotoTag backend is running 🚀"}