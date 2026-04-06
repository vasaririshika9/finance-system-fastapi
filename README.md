#  Finance Tracker Backend (FastAPI)

##  Overview

This project is a Python-based backend system for managing and analyzing financial transactions. It allows users to create, view, update, and delete financial records, along with generating useful summaries such as total income, expenses, and balance.

The system is designed with clean architecture principles, focusing on maintainability, readability, and proper separation of concerns.

---

##  Features

###  Transaction Management

* Create financial records
* View all transactions
* Delete transactions
* (Optional: extendable to update)

###  Financial Summary

* Total income
* Total expenses
* Current balance

###  Backend Design

* Modular structure (models, schemas, CRUD, routes)
* Clear separation of business logic
* Scalable architecture

### ✔️ Validation

* Input validation using Pydantic
* Ensures correct transaction type (income/expense)

---

##  Tech Stack

* **Python**
* **FastAPI**
* **SQLite**
* **SQLAlchemy**
* **Pydantic**

---

##  Database

This project uses **SQLite**, a lightweight file-based database.

* Database file: `finance.db`
* Automatically created on first run
* No external setup required

---

##  Project Structure

```
Finance_system/
│
├── app/
│   ├── main.py          # Entry point
│   ├── models.py        # Database models
│   ├── schemas.py       # Request/response validation
│   ├── crud.py          # Database operations
│   ├── database.py      # DB connection setup
│   └── __init__.py
│
├── venv/
├── finance.db           # SQLite database (auto-created)
└── README.md
```

---

## ⚙️ Setup Instructions

### 1. Clone / Download Project

```
cd Finance_system
```

---

### 2. Create Virtual Environment

```
python -m venv venv
```

Activate it:

**Windows:**

```
venv\Scripts\activate
```

---

### 3. Install Dependencies

```
pip install fastapi uvicorn sqlalchemy pydantic
```

---

### 4 Run the Server

```
uvicorn app.main:app --reload
```

---

### Open API Docs

Open in browser:

```
http://127.0.0.1:8000/docs
```

---

##  API Usage

###  Create Transaction

POST `/transactions/`

Example:

```json
{
  "amount": 1000,
  "type": "income",
  "category": "salary",
  "date": "2026-04-06",
  "notes": "monthly salary"
}
```

---

###  Get All Transactions

GET `/transactions/`

---

###  Delete Transaction

DELETE `/transactions/{id}`

---

###  Get Summary

GET `/summary/`

Returns:

```json
{
  "total_income": 5000,
  "total_expense": 2000,
  "balance": 3000
}
```

---

##  Design Decisions

* **FastAPI** was chosen for its speed, simplicity, and automatic validation.
* **SQLite** was used for simplicity and ease of setup (no external server required).
* **SQLAlchemy ORM** ensures clean and scalable database interaction.
* Code is structured to separate:

  * API routes
  * database logic
  * validation schemas

---

##  Future Improvements

* Add update transaction endpoint
* Add filtering (by date, category)
* Implement authentication & roles
* Add pagination
* Export data (CSV/JSON)

---

##  Notes

* The application is designed for demonstration and learning purposes.
* SQLite is used for simplicity, but the system can be extended to support MySQL or PostgreSQL.

---

##  Conclusion

This project demonstrates:

* Strong Python backend fundamentals
* Clean architecture design
* Proper data handling and validation
* Real-world API development approach

---
## 📸 API Documentation

![Swagger UI](assests/swagger.png)
![Swagger UI](assests/post1.png)
![Swagger UI](assests/post2.png)
![Swagger UI](assests/post3.png)
![Swagger UI](assests/get1.png)
![Swagger UI](assests/get2.png)
![Swagger UI](assests/get_summary1.png)
![Swagger UI](assests/get_summary2.png)
![Swagger UI](assests/delete1.png)
![Swagger UI](assests/delete2.png)
![Swagger UI](assests/delete3.png)