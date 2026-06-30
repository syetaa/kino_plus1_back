from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import movies

app = FastAPI(title="Kino+ API", description="Бэкенд для Kino+ без регистрации", version="1.0.0")

# Разрешаем фронту стучаться с любого origin (для разработки)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(movies.router, prefix="/movies", tags=["movies"])


@app.get("/")
def root():
    return {"status": "ok", "service": "Kino+ API"}
