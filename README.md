# Task Management API
A simple Flask-based REST API for managing tasks.
## Features
- Create tasks with title and description.
- List all tasks with optional status filtering.
- Update task status (pending/completed).
- Delete tasks.
- SQLite database for persistent storage.
- Business rule validation (completed tasks cannot be updated).

## Technical Requirements
- **Python Version:** 3.8 or higher
- **Framework:** Flask
- **Database:** SQLite (SQLAlchemy ORM)

## Setup Instructions

1. **Clone or download the project.**
2. **(Optional) Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/Scripts/activate  # On Windows
   ```
3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
4. **Run the application:**
   ```bash
   python app.py
   ```
   The API will be available at `http://127.0.0.1:5000`.

## API Endpoints & Sample Requests

### 1. Create Task
- **URL:** `POST /task`
- **Body:** `{ "title": "My Task", "description": "Optional details" }`
- **Curl:**
  ```bash
  curl -X POST http://127.0.0.1:5000/task \
       -H "Content-Type: application/json" \
       -d "{\"title\": \"Buy groceries\", \"description\": \"Milk, Bread, Eggs\"}"
  ```

### 2. Get All Tasks
- **URL:** `GET /task`
- **Query Parameter:** `status` (optional: `pending` or `completed`)
- **Curl:**
  ```bash
  curl http://127.0.0.1:5000/task
  # Filter by status
  curl http://127.0.0.1:5000/task?status=completed
  ```

### 3. Update Task Status
- **URL:** `PUT /tasks/{task_id}`
- **Body:** `{ "status": "completed" }`
- **Curl:**
  ```bash
  curl -X PUT http://127.0.0.1:5000/task/1 \
       -H "Content-Type: application/json" \
       -d "{\"status\": \"completed\"}"
  ```

### 4. Delete Task
- **URL:** `DELETE /task/{id}`
- **Curl:**
  ```bash
  curl -X DELETE http://127.0.0.1:5000/task/1
  ```

## Assumptions & Decisions
- **Database:** Used SQLite instead of in-memory storage to satisfy the optional enhancement and provide persistence.
- **Business Rule:** "A completed task cannot be updated" is interpreted as: once a task is marked `completed`, its status cannot be changed back to `pending` or updated in any other way via the status endpoint.
- **Input Validation:** Added basic validation to ensure the `title` is present for creation and the `status` is valid for updates.
- **Empty Description:** If no description is provided, it defaults to an empty string.
