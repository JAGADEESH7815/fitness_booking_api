Fitness Booking API
Project Overview

Fitness Booking API is a FastAPI-based backend system that allows users to:

Sign up and manage their profiles

View, create, and manage fitness classes

Book available classes

Automatically handle date-times in IST (Indian Standard Time)

The API uses SQLite as the database and SQLAlchemy as ORM.

fitness_booking_api/
│
├─ app/
│  ├─ __init__.py
│  ├─ main.py               # FastAPI app entry point
│  ├─ database.py           # Database connection and Base metadata
│  ├─ models.py             # SQLAlchemy models (User, FitnessClass, Booking)
│  ├─ schemas.py            # Pydantic schemas for request/response
│  ├─ crud.py               # Database CRUD operations
│  ├─ auth.py               # Authentication utilities (JWT, password hashing)
│  └─ routers/
│     ├─ users.py           # User signup/login routes
│     ├─ classes.py         # Fitness class routes
│     └─ bookings.py        # Booking routes
│
├─ requirements.txt         # Python dependencies
└─ README.md                # Project documentation


Setup Instructions

Clone the repository

git clone <your-repo-url>
cd fitness_booking_api


Create a virtual environment

python -m venv venv


Activate the virtual environment

Windows:

venv\Scripts\activate


Linux/macOS:

source venv/bin/activate


Install dependencies

pip install -r requirements.txt


Initialize the database

If using SQLite, ensure database.db exists.

Create tables automatically using:

python -c "from app import database; database.Base.metadata.create_all(bind=database.engine)"


How to Run Locally

Start the FastAPI server using Uvicorn:

uvicorn app.main:app --reload


Server will run at: http://127.0.0.1:8000

Interactive API docs: http://127.0.0.1:8000/docs

Alternative API docs (ReDoc): http://127.0.0.1:8000/redoc


API Usage Examples
1. Sign up a new user
curl -X POST "http://127.0.0.1:8000/users/signup" \
-H "Content-Type: application/json" \
-d '{
  "name": "Munna",
  "email": "munnamalla0123@gmail.com",
  "password": "munna123"
}'

2. Create a new class
curl -X POST "http://127.0.0.1:8000/classes/classes/" \
-H "Content-Type: application/json" \
-d '{
  "name": "Yoga Beginner",
  "instructor": "Ramesh Sharma",
  "dateTime": "2025-08-24T13:24:00",
  "availableSlots": 10
}'

3. Get all classes
curl -X GET "http://127.0.0.1:8000/classes/classes/"

4. Book a class
curl -X POST "http://127.0.0.1:8000/bookings/bookings/" \
-H "Content-Type: application/json" \
-H "Authorization: Bearer <your-token>" \
-d '{
  "class_id": 1
}'

5. Get user bookings
curl -X GET "http://127.0.0.1:8000/bookings/bookings/" \
-H "Authorization: Bearer <your-token>"


✅ All dateTime values returned by the API are automatically converted to IST.

Postman Collection

You can import the following JSON into Postman to test all endpoints instantly:

{
  "info": {
    "_postman_id": "fitness-booking-api",
    "name": "Fitness Booking API",
    "schema": "https://schema.getpostman.com/json/collection/v2.1.0/collection.json"
  },
  "item": [
    {
      "name": "Sign Up User",
      "request": {
        "method": "POST",
        "header": [
          { "key": "Content-Type", "value": "application/json" }
        ],
        "body": {
          "mode": "raw",
          "raw": "{\n  \"name\": \"Munna\",\n  \"email\": \"munnamalla0123@gmail.com\",\n  \"password\": \"munna123\"\n}"
        },
        "url": { "raw": "http://127.0.0.1:8000/users/signup", "protocol": "http", "host": ["127.0.0.1"], "port": "8000", "path": ["users","signup"] }
      }
    },
    {
      "name": "Create Class",
      "request": {
        "method": "POST",
        "header": [
          { "key": "Content-Type", "value": "application/json" }
        ],
        "body": {
          "mode": "raw",
          "raw": "{\n  \"name\": \"Yoga Beginner\",\n  \"instructor\": \"Ramesh Sharma\",\n  \"dateTime\": \"2025-08-24T13:24:00\",\n  \"availableSlots\": 10\n}"
        },
        "url": { "raw": "http://127.0.0.1:8000/classes/classes/", "protocol": "http", "host": ["127.0.0.1"], "port": "8000", "path": ["classes","classes"] }
      }
    },
    {
      "name": "Get Classes",
      "request": {
        "method": "GET",
        "header": [],
        "url": { "raw": "http://127.0.0.1:8000/classes/classes/", "protocol": "http", "host": ["127.0.0.1"], "port": "8000", "path": ["classes","classes"] }
      }
    },
    {
      "name": "Book Class",
      "request": {
        "method": "POST",
        "header": [
          { "key": "Content-Type", "value": "application/json" },
          { "key": "Authorization", "value": "Bearer <your-token>" }
        ],
        "body": {
          "mode": "raw",
          "raw": "{\n  \"class_id\": 1\n}"
        },
        "url": { "raw": "http://127.0.0.1:8000/bookings/bookings/", "protocol": "http", "host": ["127.0.0.1"], "port": "8000", "path": ["bookings","bookings"] }
      }
    },
    {
      "name": "Get Bookings",
      "request": {
        "method": "GET",
        "header": [
          { "key": "Authorization", "value": "Bearer <your-token>" }
        ],
        "url": { "raw": "http://127.0.0.1:8000/bookings/bookings/", "protocol": "http", "host": ["127.0.0.1"], "port": "8000", "path": ["bookings","bookings"] }
      }
    }
  ]
}


Instructions:

Open Postman → Click Import → Paste the JSON → Click Import.

Replace <your-token> with the JWT received after login.

Test all endpoints directly.