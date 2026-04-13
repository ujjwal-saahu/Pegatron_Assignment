# Pegatron Assignment

This project is a FastAPI-based backend assignment for managing users, uploading CSV data, and calculating average age by first letter of the user's name.

## Project Overview

The application provides a simple REST API with the following features:

- Create a user
- Delete a user by ID
- Get all users
- Upload users from a CSV file
- Calculate average age grouped by the first letter of the user's name

## Tech Stack

- Python
- FastAPI
- Pandas
- Uvicorn
- Pydantic
- unittest / FastAPI TestClient
- Docker
- Docker Compose

## Project Structure

\\\
Pegatron_Assignment/
¢x
¢u¢w¢w main.py
¢u¢w¢w test_app.py
¢u¢w¢w requirements.txt
¢u¢w¢w Dockerfile
¢u¢w¢w docker-compose.yaml
¢u¢w¢w backend_users.csv
¢|¢w¢w README.md
\\\

## API Endpoints

### 1. Root endpoint
**GET /**
Returns a welcome message and available endpoints.

### 2. Create user
**POST /create_user/**

Request body:
\\\json
{
  "name": "Alice",
  "age": 25
}
\\\

Validation:
- Name cannot be empty
- Age cannot be 999

### 3. Delete user
**DELETE /delete_user/{user_id}**

Deletes a user by ID.

### 4. Get users
**GET /get_users/**

Returns all users currently stored in memory.

### 5. Upload CSV
**POST /upload_csv/**

Uploads a CSV file with required columns:

\\\
name,age
Alice,25
Bob,30
\\\

### 6. Average age
**GET /average_age/**

Groups users by the first letter of their name and returns average age for each group.

Example output:
\\\json
{
  "average_age_by_first_letter": {
    "A": 25.0,
    "B": 30.0
  }
}
\\\

## How to Run Locally

### 1. Create virtual environment
\\\ash
python -m venv .venv
\\\

### 2. Activate virtual environment

#### Windows PowerShell
\\\ash
.venv\Scripts\Activate.ps1
\\\

### 3. Install dependencies
\\\ash
pip install -r requirements.txt
\\\

### 4. Run the FastAPI app
\\\ash
uvicorn main:app --reload
\\\

The app will run at:
\\\
http://127.0.0.1:8000
\\\

Swagger UI:
\\\
http://127.0.0.1:8000/docs
\\\

## How to Run Tests

\\\ash
python -m unittest test_app.py
\\\

or

\\\ash
pytest
\\\

## Docker Support

### Build and run with Docker Compose
\\\ash
docker-compose up --build
\\\

## Notes

- User data is currently stored in memory, so it will be lost when the server restarts.
- CSV upload expects UTF-8 encoded files.
- The project includes Docker support and basic API tests.

## Author

Ujjwal Sahu
