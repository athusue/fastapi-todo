# FastAPI Task Manager API (JWT Auth)

## Overview

This is a REST API for task management built with FastAPI.
The application includes user authentication and allows each user to manage their own tasks.

## Features

* User registration and login
* JWT authentication (via headers or cookies)
* Create tasks
* Get all user tasks
* Update tasks
* Access control (users can only modify their own tasks)

## Tech Stack

* Python
* FastAPI
* SQLAlchemy
* SQLite
* AuthX (JWT authentication)

## Project Structure

* `main.py` – main application and routes
* `models.py` – database models
* `schemas.py` – Pydantic schemas
* `crud.py` – database operations
* `database.py` – database connection and session
* `todo.db` – SQLite database

## Authentication

The project uses JWT authentication:

* Token is created on login
* Stored in cookies or passed via headers
* Protected routes require authentication

## Endpoints

### Auth

* `POST /register` – register a new user
* `POST /login` – login and receive JWT token

### Tasks (Protected)

* `POST /tasks/` – create task
* `GET /tasks/` – get all user tasks
* `PATCH /tasks/{task_id}` – update task

## Access Control

* Each task belongs to a specific user
* Users cannot access or modify чужие задачи
* Validation is done on each update request

## How It Works

1. User registers
2. Logs in and receives JWT token
3. Token is used for authorized requests
4. User can create and manage only their own tasks

## Run Locally

1. Install dependencies:

```bash
pip install fastapi uvicorn sqlalchemy authx
```

2. Run server:

```bash
uvicorn main:app --reload
```

3. Open docs:

```
http://127.0.0.1:8000/docs
```

## Notes

* Simple SQLite database is used for development
* Passwords are stored as plain text (for demo purposes only)
* Can be extended with hashing, roles, and more complex logic

## Purpose

This project demonstrates:

* Building REST APIs with FastAPI
* Working with databases via SQLAlchemy
* Implementing authentication (JWT)
* Structuring backend applications

## Contact

Discord: athusue
Email: [athusue@gmail.com](mailto:athusue@gmail.com)
