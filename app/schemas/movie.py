from pydantic import BaseModel
from typing import Optional


class Movie(BaseModel):
    id: int
    title: str
    year: int
    genre: str
    rating: float
    duration: Optional[str] = None      # "2h 49m"
    description: Optional[str] = None
    icon: Optional[str] = None          # ti-movie, ti-flame, etc.
    poster_style: Optional[str] = None  # poster-1, poster-2, etc.
    trending: bool = False
    recommended: bool = False
