from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from app import models, schemas, crud
from app.database import engine, SessionLocal

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# DB Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Create Transaction
@app.post("/transactions/", response_model=schemas.TransactionResponse)
def create(txn: schemas.TransactionCreate, db: Session = Depends(get_db)):
    return crud.create_transaction(db, txn)

# Get All Transactions
@app.get("/transactions/", response_model=list[schemas.TransactionResponse])
def read(db: Session = Depends(get_db)):
    return crud.get_transactions(db)

# Delete Transaction
@app.delete("/transactions/{txn_id}")
def delete(txn_id: int, db: Session = Depends(get_db)):
    txn = crud.delete_transaction(db, txn_id)
    if not txn:
        raise HTTPException(status_code=404, detail="Not found")
    return {"message": "Deleted"}
@app.get("/summary/")
def summary(db: Session = Depends(get_db)):
    txns = crud.get_transactions(db)

    income = sum(t.amount for t in txns if t.type == "income")
    expense = sum(t.amount for t in txns if t.type == "expense")

    return {
        "total_income": income,
        "total_expense": expense,
        "balance": income - expense
    }
@app.get("/")
def home():
    return {"message": "Finance API is running "}