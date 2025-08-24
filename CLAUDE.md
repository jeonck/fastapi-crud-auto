# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## FastAPI CRUD Project

This is a FastAPI-based CRUD (Create, Read, Update, Delete) application project.

## Development Commands

### Setup and Installation
```bash
# Install dependencies
pip install -r requirements.txt

# Install development dependencies (if available)
pip install -r requirements-dev.txt
```

### Running the Application
```bash
# Start development server with hot reload
uvicorn main:app --reload

# Start production server
uvicorn main:app --host 0.0.0.0 --port 8000
```

### Testing
```bash
# Run all tests
pytest

# Run tests with coverage
pytest --cov=.

# Run specific test file
pytest tests/test_main.py

# Run tests in verbose mode
pytest -v
```

### Code Quality
```bash
# Format code with black
black .

# Lint with flake8
flake8 .

# Type checking with mypy
mypy .

# Sort imports
isort .
```

## Architecture

### Typical FastAPI CRUD Structure
- `main.py` - FastAPI application instance and route definitions
- `models/` - Database models (SQLAlchemy/Pydantic)
- `schemas/` - Request/response schemas (Pydantic models)
- `crud/` - Database operations (Create, Read, Update, Delete)
- `database.py` - Database connection and session management
- `dependencies.py` - Dependency injection functions
- `routers/` - API route handlers organized by resource
- `tests/` - Test files

### Common Patterns
- Use Pydantic models for request/response validation
- SQLAlchemy for ORM and database operations
- Dependency injection for database sessions
- Router separation for different resource endpoints
- Environment-based configuration management

## Database

### Migrations (if using Alembic)
```bash
# Create new migration
alembic revision --autogenerate -m "description"

# Apply migrations
alembic upgrade head

# Downgrade migration
alembic downgrade -1
```

## Environment Variables
Common environment variables for FastAPI projects:
- `DATABASE_URL` - Database connection string
- `SECRET_KEY` - JWT/session secret
- `DEBUG` - Debug mode flag
- `CORS_ORIGINS` - Allowed CORS origins