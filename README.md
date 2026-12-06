# FlyRank Auth API

A RESTful authentication API built with **FastAPI** and **Supabase Authentication**.

This project implements user registration, login, logout, and protected endpoints using Bearer token authentication.

## Features

- User registration with email and password
- User login with Supabase Authentication
- Access and refresh token handling
- Protected endpoints using Bearer authentication
- JWT verification through Supabase
- Public endpoint accessible without authentication
- Interactive API documentation with Swagger UI
- Automated API tests using pytest

## Tech Stack

- Python 3.12
- FastAPI
- Supabase
- Uvicorn
- Pydantic
- python-dotenv
- pytest

## Project Structure

```text
flyrank-auth-api/
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── screenshots/
│   └── swagger-docs.png
└── tests/
    └── test_main.py
```

## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/tarekabdelahad/flyrank-auth-api.git
cd flyrank-auth-api
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
SUPABASE_URL=your_supabase_project_url
SUPABASE_KEY=your_supabase_publishable_key
PORT=8000
```

Replace the placeholder values with your own Supabase project credentials. Never commit your `.env` file.

### 5. Run the API

```bash
uvicorn main:app --reload
```

The API will be available at:

`http://127.0.0.1:8000`

## API Endpoints

| Method | Endpoint | Description | Authentication |
|---|---|---|---|
| POST | `/auth/signup` | Register a new user | Public |
| POST | `/auth/login` | Log in and receive tokens | Public |
| POST | `/auth/logout` | Log out the user | Bearer token |
| GET | `/protected/profile` | Get authenticated user profile | Bearer token |
| GET | `/public/info` | Get public API information | Public |
| GET | `/` | API health check | Public |

## API Documentation

Interactive Swagger documentation is available at:

`http://127.0.0.1:8000/docs`

![Swagger API Documentation](screenshots/swagger-docs.png)

## Running Tests

Run the automated test suite using:

```bash
python -m pytest -v
```

The test suite currently covers:

- Home endpoint
- Public information endpoint
- Protected profile endpoint




**Tarek Abdelahad**

GitHub: [tarekabdelahad](https://github.com/tarekabdelahad)