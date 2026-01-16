from fastapi import FastAPI
from app.service import (
    load_expenses,
    add_expense,
    delete_expense
)

app = FastAPI(title="Expense Tracker API")

@app.get("/")
def root():
    return {"message": "Expense Tracker API is running"}

@app.get("/expenses")
def get_expenses():
    return load_expenses()

@app.post("/expenses")
def create_expense(expense: dict):
    return add_expense(expense)

@app.delete("/expenses/{index}")
def remove_expense(index: int):
    return delete_expense(index)
