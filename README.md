# FastAPI Blog

A modern blog application built with FastAPI, featuring user authentication, posts management, and AWS S3 image uploads.

## Table of Contents

- [Prerequisites](#prerequisites)
- [Project Setup](#project-setup)
- [Running the Application](#running-the-application)
- [Database Management](#database-management)
- [Project Structure](#project-structure)

## Prerequisites

### System Requirements

- **macOS or Linux**
- **Docker** and **Docker Compose** (for PostgreSQL)
- **Python 3.12+** (will be managed by uv)

### Required Tools

1. **uv** - Fast Python package manager (replaces pip/venv)
2. **Docker & Docker Compose** - For running PostgreSQL

## Project Setup

### Step 1: Install uv

#### macOS
```bash
brew install uv
```

#### Linux (Ubuntu/Debian)
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

#### Verify Installation
```bash
uv --version
```

### Step 2: Clone the Repository (if needed)
```bash
cd /path/to/fastapi-blog
```

### Step 3: Create Virtual Environment and Install Dependencies

Navigate to the project directory and let uv create and manage your environment:

```bash
# uv automatically creates a virtual environment and installs dependencies
uv sync
```

This will:
- Create a `.venv` directory (Python virtual environment)
- Install all project dependencies from `pyproject.toml`
- Install development dependencies (pytest, moto, etc.)

### Step 4: Create Environment Configuration

Copy the example environment file and update it with your configuration:

```bash
cp .env.example .env
```

Then edit the `.env` file and update the following values:
- **`POSTGRES_PASSWORD`** - Use a secure password (different from example)
- **`SECRET_KEY`** - Use a long random string (minimum 32 characters, unique per environment)
- **`S3_BUCKET_NAME`** - Your AWS S3 bucket name (if using image uploads)
- **`S3_ACCESS_KEY_ID`** & **`S3_SECRET_ACCESS_KEY`** - Your AWS credentials (if using image uploads)
- **`MAIL_USERNAME`** & **`MAIL_PASSWORD`** - SMTP credentials (if using email features)

See [.env.example](.env.example) for all available configuration options.

### Step 5: Start PostgreSQL with Docker Compose

```bash
docker-compose up -d
```

This will:
- Start a PostgreSQL 18 container named `fastapi-blog-db`
- Create the database specified in your `.env` file
- Mount a persistent volume for data storage
- Run health checks to ensure the database is ready

Verify the database is running:
```bash
docker-compose ps
```

You should see the PostgreSQL container running with status `healthy` or `up`.

### Step 6: Run Database Migrations

Alembic manages database schema migrations. Run all pending migrations:

#### Local Development
```bash
uv run alembic upgrade head
```

#### Using Docker Compose
```bash
docker-compose exec app alembic upgrade head
```

This will:
- Apply all migrations from the `alembic/versions/` directory
- Create all necessary tables in the PostgreSQL database

### Step 7: Seed the Database (Optional)

Populate the database with sample data:

#### Local Development
```bash
uv run python populate_db.py
```

#### Using Docker Compose
```bash
docker-compose exec app python populate_db.py
```

This script will:
- Create sample user accounts
- Create sample blog posts
- Upload profile pictures to S3 (if configured)
- Set up the initial database state for testing

## Running the Application

### Option 1: Local Development (Recommended for Development)

```bash
uv run fastapi dev main.py
```

The API will be available at: **http://localhost:8000**

### Option 2: Using Docker Compose (Production-like Setup)

```bash
# Build and start all services
docker-compose up --build

# Or run in background
docker-compose up -d --build
```

The API will be available at: **http://localhost:8080**

### Access the Application

- **Web Interface:** http://localhost:8000 (local) / http://localhost:8080 (Docker)
- **API Documentation (Swagger UI):** http://localhost:8000/docs (local) / http://localhost:8080/docs (Docker)
- **Alternative Docs (ReDoc):** http://localhost:8000/redoc (local) / http://localhost:8080/redoc (Docker)

## Database Management

### Running Migrations

#### Local Development
```bash
uv run alembic upgrade head
```

#### Using Docker Compose
```bash
docker-compose exec app alembic upgrade head
```

#### Create New Migration
```bash
# Local
uv run alembic revision --autogenerate -m "migration message"

# Docker
docker-compose exec app alembic revision --autogenerate -m "migration message"
```

### View Database Schema

Connect to the PostgreSQL database directly:

```bash
docker exec -it fastapi-blog-db psql -U bloguser -d blogdb
```

### Reset Database

If you need to start fresh:

```bash
# Stop containers
docker-compose down

# Remove volumes (WARNING: This deletes all data!)
docker volume rm postgres_data

# Start fresh
docker-compose up -d

# Re-run migrations and seed
docker-compose exec app alembic upgrade head
docker-compose exec app python populate_db.py
```

### Stop Database

```bash
docker-compose down
```

This stops the PostgreSQL container but preserves data.

## Project Structure

```
fastapi-blog/
├── alembic/                 # Database migrations
│   └── versions/           # Migration scripts
├── routers/                # API route handlers
│   ├── posts.py
│   └── users.py
├── templates/              # Jinja2 HTML templates
├── static/                 # CSS, JavaScript, images
├── media/                  # User-uploaded files
├── tests/                  # Test suite
├── main.py                 # FastAPI application entry point
├── models.py               # SQLAlchemy models
├── schemas.py              # Pydantic request/response schemas
├── database.py             # Database configuration
├── config.py               # Settings management
├── auth.py                 # Authentication utilities
├── email_utils.py          # Email functionality
├── image_utils.py          # Image processing
├── populate_db.py          # Database seeding script
├── pyproject.toml          # Project configuration & dependencies
├── docker-compose.yml      # PostgreSQL container configuration
└── README.md              # This file
```

## Useful Commands

### Virtual Environment

```bash
# Activate the environment (if needed)
source .venv/bin/activate

# Run a Python command
uv run python script.py

# Add a new dependency
uv add package-name

# Add a dev dependency
uv add --dev package-name
```

### Database Migrations

```bash
# Create a new migration
uv run alembic revision --autogenerate -m "Description of changes"

# View migration history
uv run alembic history

# Downgrade to previous migration
uv run alembic downgrade -1
```

### Testing

```bash
# Run all tests
uv run pytest

# Run with verbose output
uv run pytest -v

# Run specific test file
uv run pytest tests/test_posts.py
```

## Troubleshooting

### PostgreSQL Connection Issues

If you get a connection error:

1. Verify Docker is running: `docker ps`
2. Check database status: `docker-compose ps`
3. View database logs: `docker-compose logs postgres`
4. Ensure `.env` file has correct credentials

### Migration Errors

If migrations fail:

```bash
# Check current revision
uv run alembic current

# View migration status
uv run alembic heads
```

### Port Already in Use

If port 5432 (PostgreSQL) or 8000 (API) is in use:

1. Change PostgreSQL port in `docker-compose.yml`
2. Run FastAPI on a different port: `uv run fastapi dev main.py --port 8001`

## Notes

- The project uses **SQLAlchemy 2.0** with async support
- Authentication uses **JWT tokens** stored in httponly cookies
- Profile images are stored in **AWS S3** or local filesystem
- Email notifications use **aiosmtplib** for async SMTP
- The project includes comprehensive tests using **pytest**

