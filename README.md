# Fast Expense Tracker Service

This project is a Fast Expense Tracker Service. Below are the useful commands for building, running, and managing the application using Docker.

## Docker Commands

### 1. Build Image
Build the Docker image.
```bash
docker-compose build
```
Force a clean build after a dependency change.
```bash
docker-compose build --no-cache
```

### 2. Start Containers
Start the containers in the foreground.
```bash
docker-compose up
```
Start the containers in detached mode (background).
```bash
docker-compose up -d
```

### 3. Stop Containers
Stop the containers.
```bash
docker-compose down
```
Stop the containers but keep valid volumes (remove orphans).
```bash
docker-compose down --remove-orphans
```
Stop the containers and delete volumes (WARNING: This will delete your database data).
```bash
docker-compose down -v
```

### 4. Application Logs
View logs.
```bash
docker-compose logs
```
Follow logs live.
```bash
docker-compose logs -f
```
Follow logs for the `web` service only.
```bash
docker-compose logs -f web
```

## Database & Shell Access

### Access Postgres Shell
Connect to the running PostgreSQL database.
```bash
docker-compose exec db psql -U postgres -d fastapi_db
```

### Access Application Container Shell
Open a shell inside the `web` (FastAPI) container.
```bash
# Bash
docker-compose exec web bash

# Sh (if bash is not available)
docker-compose exec web sh
```
Run a Python command directly inside the container.
```bash
docker-compose exec web python
```

## Database Migrations
Run Alembic migrations inside the container.

Generate a new migration (replace "message" with your migration message):
```bash
docker-compose exec web alembic revision --autogenerate -m "message"
```
Apply migrations to the database:
```bash
docker-compose exec web alembic upgrade head
```
