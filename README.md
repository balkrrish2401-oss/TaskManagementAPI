# Task Management API

A RESTful Task Management API built using Python, FastAPI, and PostgreSQL.

This project allows users to register, authenticate, and manage their tasks through secure API endpoints. It implements JWT-based authentication, role-based authorization, and user-specific task access.

The API also includes input validation, password hashing, database migrations, and structured error handling.

## Features

- User registration and login
- Password hashing using bcrypt
- JWT-based authentication
- Token expiration and validation
- Role-based authorization (Admin and User)
- Create, retrieve, update, and delete tasks (CRUD)
- User-specific task ownership and access control
- Admin access to manage tasks
- Password change functionality
- Input validation using Pydantic
- Database migrations using Alembic
- HTTP error handling and appropriate status codes

## Technologies Used

- **Programming Language:** Python
- **Backend Framework:** FastAPI
- **Database:** PostgreSQL
- **ORM:** SQLAlchemy
- **Data Validation:** Pydantic
- **Authentication:** OAuth2 and JWT (JSON Web Tokens)
- **Password Hashing:** Passlib and bcrypt
- **Database Migrations:** Alembic
- **API Documentation:** Swagger UI (OpenAPI)
- **Server:** Uvicorn

## Project Structure

```text
TaskManagementAPI/
│
├── alembic/
│   ├── versions/
│   ├── env.py
│   ├── README
│   └── script.py.mako
│
├── routers/
│   ├── __init__.py
│   ├── admin.py
│   ├── auth.py
│   ├── tasks.py
│   └── users.py
│
├── alembic.ini
├── database.py
├── main.py
├── models.py
├── README.md
├── requirements.txt
└── .env.example
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/balkrrish2401-oss/TaskManagementAPI.git
```

### 2. Navigate to the project directory

```bash
cd TaskManagementAPI
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure environment variables

Create a `.env` file in the project root directory.

Add the following variables:

```env
DATABASE_URL=postgresql+psycopg2://postgres:YOUR_PASSWORD@localhost:5433/task
SECRET_KEY=YOUR_SECRET_KEY
```

Replace the placeholders with your PostgreSQL credentials and a securely generated JWT secret key.

### 7. Configure PostgreSQL

Create an empty PostgreSQL database named `task` and ensure the database connection details in `.env` are correct.

### 8. Apply database migrations

```bash
alembic upgrade head
```

This command creates the database tables and applies all database schema migrations.

### 9. Start the application

```bash
uvicorn main:app --reload
```

### 10. Open API documentation

Visit:

http://127.0.0.1:8000/docs


## Authentication and Authorization

The API uses OAuth2 with JWT (JSON Web Tokens) to secure protected endpoints.

### Authentication

- Users can register with their details.
- Passwords are hashed using bcrypt before being stored in the database.
- Users authenticate using their username and password.
- Upon successful login, the API generates a JWT access token.
- Protected endpoints require a valid Bearer token.
- Expired or invalid tokens are rejected.

### Authorization

- Role-based access control distinguishes between Admin and regular Users.
- Regular users can access and manage only their own tasks.
- Admin users have elevated privileges to manage tasks across users.
- Unauthorized access to restricted endpoints is rejected.

### Password Management

- Authenticated users can change their passwords by providing their current password and a new password.
- New passwords are hashed before being stored.

## API Endpoints

### Authentication (`/auth`)

| Method | Endpoint | Description |
| ------ | -------- | ----------- |
| POST | `/auth/` | Register a new user account |
| POST | `/auth/token` | Authenticate user credentials and generate a JWT access token |

### Tasks (`/tasks`)

| Method | Endpoint | Description |
| ------ | -------- | ----------- |
| POST | `/tasks/` | Create a new task for the authenticated user |
| GET | `/tasks/` | Retrieve all tasks belonging to the authenticated user |
| GET | `/tasks/{task_id}` | Retrieve a specific task belonging to the authenticated user |
| PUT | `/tasks/{task_id}` | Update an existing task belonging to the authenticated user |
| DELETE | `/tasks/{task_id}` | Delete a task belonging to the authenticated user |

### Admin (`/admin`)

| Method | Endpoint | Description |
| ------ | -------- | ----------- |
| GET | `/admin/tasks` | Retrieve all tasks from the database (Admin only) |
| DELETE | `/admin/task/{task_id}` | Delete a task by ID (Admin only) |

### Users (`/user`)

| Method | Endpoint | Description |
| ------ | -------- | ----------- |
| GET | `/user/` | Retrieve authenticated user profile |
| PUT | `/user/password` | Change user password |
