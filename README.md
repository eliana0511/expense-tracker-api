# 💰 Expense Tracker API

A simple backend **Expense Tracker API** built with **FastAPI**.  
This project converts a legacy Python script into a clean REST API and demonstrates backend fundamentals such as routing, request validation, and data handling.

---

## 🚀 Features

- View all expenses
- Add a new expense
- Delete an expense by index
- Automatic interactive API docs (Swagger UI)
- Clear separation between API layer and service logic

---

## 🧱 Tech Stack

- **Python 3**
- **FastAPI**
- **Uvicorn**
- In-memory storage (no database yet)

---

## 📁 Project Structure

expense-tracker-api/
│
├── app/
│ ├── main.py # API routes
│ └── service.py # Expense logic
│
├── legacy_script.py # Original CLI-based expense tracker
├── requirements.txt
└── README.md


---

## ▶️ How to Run Locally

1. **Clone the repository**
```bash
git clone https://github.com/eliana0511/expense-tracker-api.git
cd expense-tracker-api
```

2. Create and activate a virtual environment
python3 -m venv .venv
source .venv/bin/activate

3. Install dependencies
pip install -r requirements.txt

4.Start the server
   uvicorn app.main:app --reload

6.Open the API docs
   http://127.0.0.1:8000/docs

   📌 API Endpoints
Method	Endpoint	Description
GET	/	Health check
GET	/expenses	Get all expenses
POST	/expenses	Add a new expense
DELETE	/expenses/{index}	Remove an expense

🧪 Example Request

POST /expenses

{
  "name": "Popmart purchase",
  "category": "Collectibles",
  "amount": 42
}

🔄 Future Improvements

Add persistent storage (SQLite / PostgreSQL)

Input validation enhancements

Authentication

Docker support

📝 Notes

This project is intended for learning and portfolio purposes and focuses on backend API design rather than UI.

👤 Author

Ally
Computer Science Student | Backend & API Development
