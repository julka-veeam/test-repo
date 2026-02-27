# Task Manager API

A simple REST API for managing tasks, built with Python and Flask.

## Features

- Create, read, update, and delete tasks
- Filter tasks by status (pending, in_progress, done)
- Search tasks by title
- Basic input validation

## Getting Started

### Prerequisites

- Python 3.9+
- pip

### Installation

```bash
git clone https://github.com/julka-veeam/test-repo.git
cd test-repo
pip install -r requirements.txt
```

### Running the app

```bash
python app.py
```

The API will be available at `http://localhost:5000`.

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /tasks | List all tasks |
| GET | /tasks/:id | Get a single task |
| POST | /tasks | Create a new task |
| PUT | /tasks/:id | Update a task |
| DELETE | /tasks/:id | Delete a task |
| GET | /tasks?status=done | Filter by status |

## Running Tests

```bash
python -m pytest tests/ -v
```

## License

MIT
