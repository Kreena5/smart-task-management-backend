# Smart Task Management Backend System

A backend task management system built with **Python, FastAPI, REST APIs, SQLAlchemy, and MySQL**.

## Features

- User management
- Task creation and updates
- Task assignment across users
- Priority and status tracking
- Deadline tracking
- Input validation
- Error handling
- Logging
- Optimized task retrieval and reporting queries
- Postman-ready REST APIs

## Tech Stack

- Python
- FastAPI
- MySQL
- SQLAlchemy
- Pydantic
- Uvicorn

## Project Structure

```text
smart-task-management-backend/
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── crud.py
│   ├── routers/
│   │   ├── users.py
│   │   └── tasks.py
│   └── utils/
│       └── logger.py
├── .env.example
├── requirements.txt
└── README.md
```

## Setup

### 1. Create virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

On Windows:

```bash
venv\Scripts\activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Create MySQL database

```sql
CREATE DATABASE smart_task_db;
```

### 4. Create `.env`

Copy `.env.example` to `.env`:

```bash
cp .env.example .env
```

Then update your MySQL username and password.

Example:

```env
DATABASE_URL=mysql+pymysql://root:password@localhost:3306/smart_task_db
```

### 5. Run the app

```bash
uvicorn app.main:app --reload
```

Open API docs:

```text
http://127.0.0.1:8000/docs
```

## Main APIs

### Users

```http
POST /users
GET /users
GET /users/{user_id}
```

### Tasks

```http
POST /tasks
GET /tasks
GET /tasks/{task_id}
PUT /tasks/{task_id}
DELETE /tasks/{task_id}
GET /tasks/reports/summary
```

## GitHub Upload Commands

```bash
git init
git add .
git commit -m "Initial commit - smart task management backend"
git branch -M main
git remote add origin https://github.com/Kreena5/smart-task-management-backend.git
git push -u origin main
```
