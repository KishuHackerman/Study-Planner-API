# Study Planner API

A simple REST API for managing study tasks, built with Python and FastAPI.

## Features
- View all tasks
- View a task by ID
- Add a new task
- Update an existing task
- Delete a task
- Prevent duplicate task IDs

## Tech Stack
- Python
- FastAPI
- Pydantic
- Uvicorn

## Endpoints
- `GET /` - welcome message
- `GET /tasks` - retrieve all tasks
- `GET /tasks/{task_id}` - retrieve one task by ID
- `POST /tasks` - create a new task
- `PUT /tasks/{task_id}` - update a task
- `DELETE /tasks/{task_id}` - delete a task

## How to Run
1. Create and activate a virtual environment
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   
3. Start the server:
   ```bash
   uvicorn main:app --reload
