from pydantic import BaseModel, Field
from typing import Optional


class Book(BaseModel):
    id: Optional[int] = None
    title: str = Field(..., min_length=2)
    author: str
    year: int = Field(..., ge=1500, le=2025)
    price: float = Field(..., ge=0)


class BookUpdateDto(BaseModel):
    title: Optional[str] = Field(None, min_length=2)
    author: Optional[str]
    year: Optional[int] = Field(None, ge=1500, le=2025)
    price: Optional[float] = Field(None, ge=0)
