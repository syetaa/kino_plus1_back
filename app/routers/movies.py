from fastapi import APIRouter, HTTPException, Query
from typing import Optional

from app.schemas.movie import Movie
from app.mock_data import MOVIES

router = APIRouter()


@router.get("/", response_model=list[Movie])
def get_movies(
    genre: Optional[str] = Query(None, description="Фильтр по жанру, напр. 'Драма'"),
):
    """Список всех фильмов, опционально с фильтром по жанру (чипсы на фронте)."""
    if genre and genre.lower() != "все":
        return [m for m in MOVIES if m.genre.lower() == genre.lower()]
    return MOVIES


@router.get("/trending", response_model=list[Movie])
def get_trending_movies():
    """Блок 'В тренде'."""
    return [m for m in MOVIES if m.trending]


@router.get("/recommended", response_model=Movie)
def get_recommended_movie():
    """Блок 'Рекомендуем' — один featured-фильм."""
    for m in MOVIES:
        if m.recommended:
            return m
    raise HTTPException(status_code=404, detail="Нет рекомендуемого фильма")


@router.get("/search", response_model=list[Movie])
def search_movies(q: str = Query(..., min_length=1, description="Поисковый запрос")):
    """Поиск по названию фильма (строка поиска на фронте)."""
    q_lower = q.lower()
    return [m for m in MOVIES if q_lower in m.title.lower()]


@router.get("/{movie_id}", response_model=Movie)
def get_movie(movie_id: int):
    """Детали одного фильма по id."""
    for m in MOVIES:
        if m.id == movie_id:
            return m
    raise HTTPException(status_code=404, detail="Фильм не найден")
