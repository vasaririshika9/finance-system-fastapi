from pydantic import BaseModel, validator

# ✅ Create Schema
class TransactionCreate(BaseModel):
    amount: float
    type: str
    category: str
    date: str
    notes: str | None = None

    @validator("type")
    def validate_type(cls, v):
        if v not in ["income", "expense"]:
            raise ValueError("type must be 'income' or 'expense'")
        return v


# ✅ Response Schema (THIS WAS MISSING / WRONG)
class TransactionResponse(TransactionCreate):
    id: int

    class Config:
        from_attributes = True