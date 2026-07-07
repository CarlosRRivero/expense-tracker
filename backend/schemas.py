from __future__ import annotations
from pydantic import BaseModel, field_validator
from datetime import date
from typing import Optional, List


class ExpenseCreate(BaseModel):
    amount: float
    category: str
    description: str
    date: date

    @field_validator("amount")
    @classmethod
    def amount_must_be_positive(cls, v: float) -> float:
        if v <= 0:
            raise ValueError("El importe debe ser mayor que 0")
        return v

    @field_validator("category", "description")
    @classmethod
    def must_not_be_empty(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("El campo no puede estar vacío")
        return v.strip()


class ExpenseUpdate(BaseModel):
    amount: Optional[float] = None
    category: Optional[str] = None
    description: Optional[str] = None
    date: Optional[date] = None

    @field_validator("amount")
    @classmethod
    def amount_must_be_positive(cls, v: Optional[float]) -> Optional[float]:
        if v is not None and v <= 0:
            raise ValueError("El importe debe ser mayor que 0")
        return v


class ExpenseOut(BaseModel):
    id: int
    amount: float
    category: str
    description: str
    date: date

    model_config = {"from_attributes": True}


class CategorySummary(BaseModel):
    category: str
    total: float


class Summary(BaseModel):
    total: float
    by_category: List[CategorySummary]
