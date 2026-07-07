from pydantic import BaseModel, field_validator
from datetime import date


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
    amount: float | None = None
    category: str | None = None
    description: str | None = None
    date: date | None = None

    @field_validator("amount")
    @classmethod
    def amount_must_be_positive(cls, v: float | None) -> float | None:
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
    by_category: list[CategorySummary]
