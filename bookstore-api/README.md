
# Bookstore API

A RESTful Bookstore Management API built with FastAPI, PostgreSQL,
SQLAlchemy, and Docker. The application supports complete CRUD operations
and is deployed on Render using a containerized architecture.

The project focuses on clean code, separation of concerns, modular
backend development, database integration, and cloud deployment.

## Live Deployment

- **Base URL:** https://bookstore-api-ul6f.onrender.com
- **Swagger UI:** https://bookstore-api-ul6f.onrender.com/docs
- **ReDoc:** https://bookstore-api-ul6f.onrender.com/redoc
- **Health Check:** https://bookstore-api-ul6f.onrender.com/health

> The application is hosted on Render's free tier. The initial request
> may take longer if the service has been inactive.

## Features

- Create, retrieve, update, and delete books.
- PostgreSQL database integration.
- SQLAlchemy ORM with session management.
- Request and response validation using Pydantic.
- Modular application architecture.
- Automatic Swagger and OpenAPI documentation.
- Environment-based configuration.
- Docker containerization.
- Docker Compose for local multi-container development.
- Persistent database storage through Docker volumes.
- Cloud deployment on Render.

## Technology Stack

| Technology     | Purpose                         |
| -------------- | ------------------------------- |
| Python 3.12    | Programming language            |
| FastAPI        | REST API framework              |
| Pydantic       | Request and response validation |
| SQLAlchemy     | Object-relational mapping       |
| Psycopg        | PostgreSQL database driver      |
| PostgreSQL     | Relational database             |
| Uvicorn        | ASGI application server         |
| Docker         | Application containerization    |
| Docker Compose | Local container orchestration   |
| Render         | Cloud hosting                   |
| GitHub         | Version control                 |

## System Architecture

```text
                  Client
                     |
                    HTTPS
                     |
                     v
            Render Web Service
          +---------------------+
          |  Docker Container   |
          |                     |
          |     FastAPI         |
          |        |            |
          |   API Routes        |
          |        |            |
          |   Pydantic          |
          |        |            |
          |   CRUD Layer        |
          |        |            |
          |   SQLAlchemy        |
          +--------+------------+
                   |
            Private Network
                   |
                   v
           Render PostgreSQL
```

## Project Structure

```text
bookstore-api/
|
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── config.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── crud.py
│   │
│   └── routes/
│       ├── __init__.py
│       └── books.py
│
├── .env.example
├── .gitignore
├── .dockerignore
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── README.md
```

### Module Responsibilities

| Module                 | Responsibility                                      |
| ---------------------- | --------------------------------------------------- |
| `main.py`            | Application initialization and lifecycle management |
| `config.py`          | Environment variables and application settings      |
| `database.py`        | Database engine and session management              |
| `models.py`          | SQLAlchemy database models                          |
| `schemas.py`         | Pydantic request and response schemas               |
| `crud.py`            | Database operations                                 |
| `routes/books.py`    | Book management API endpoints                       |
| `Dockerfile`         | Application image configuration                     |
| `docker-compose.yml` | Local API and PostgreSQL containers                 |

## API Endpoints

| Method | Endpoint             | Description              | Status |
| ------ | -------------------- | ------------------------ | ------ |
| GET    | `/health`          | Check API availability   | 200    |
| POST   | `/books`           | Create a new book        | 201    |
| GET    | `/books`           | Retrieve all books       | 200    |
| GET    | `/books/{book_id}` | Retrieve a specific book | 200    |
| PUT    | `/books/{book_id}` | Update an existing book  | 200    |
| DELETE | `/books/{book_id}` | Delete a book            | 204    |

### API Documentation

| Endpoint          | Description             |
| ----------------- | ----------------------- |
| `/docs`         | Interactive Swagger UI  |
| `/redoc`        | ReDoc API documentation |
| `/openapi.json` | OpenAPI schema          |

## API Usage

### Create a Book

```http
POST /books
```

Request body:

```json
{
  "title": "Clean Code",
  "author": "Robert C. Martin",
  "price": 599.00,
  "stock": 20
}
```

Example response:

```json
{
  "id": 1,
  "title": "Clean Code",
  "author": "Robert C. Martin",
  "price": "599.00",
  "stock": 20
}
```

### Retrieve All Books

```http
GET /books
```

Returns a list of books ordered by ID. An empty catalog returns `[]`.

### Retrieve a Specific Book

```http
GET /books/1
```

### Update a Book

```http
PUT /books/1
```

Request body:

```json
{
  "title": "Clean Code",
  "author": "Robert C. Martin",
  "price": 699.00,
  "stock": 30
}
```

The PUT endpoint replaces the existing book details. If `stock` is
omitted, it defaults to `0`.

### Delete a Book

```http
DELETE /books/1
```

Returns `204 No Content` when the book is successfully deleted.

### Test Using cURL

```bash
curl https://bookstore-api-ul6f.onrender.com/books
```

### Error Handling

| Status Code | Description                   |
| ----------- | ----------------------------- |
| 200         | Successful request            |
| 201         | Resource successfully created |
| 204         | Resource successfully deleted |
| 404         | Book not found                |
| 422         | Request validation failed     |
| 500         | Internal server error         |

Example error response:

```json
{
  "detail": "Book not found"
}
```

## Database Schema

The application uses a PostgreSQL table named `books`.

| Column     | Data Type     | Constraints |
| ---------- | ------------- | ----------- |
| `id`     | Integer       | Primary key |
| `title`  | VARCHAR(200)  | Required    |
| `author` | VARCHAR(100)  | Required    |
| `price`  | NUMERIC(10,2) | Required    |
| `stock`  | Integer       | Default: 0  |

### Request Validation

- Title must contain between 1 and 200 characters.
- Author must contain between 1 and 100 characters.
- Price must be positive, with up to 10 digits and 2 decimal places.
- Stock must be a nonnegative integer.
- The book ID is automatically generated by the database.

Monetary values use Python's `Decimal` type and PostgreSQL's
`NUMERIC` type to preserve decimal precision.

The API serializes price values as JSON strings.

## Getting Started

### Prerequisites

- Python 3.12
- Git
- PostgreSQL
- Docker Desktop or Docker Engine with Docker Compose

A locally installed PostgreSQL server is only required when running
the application directly with Python. Docker Compose manages its own
PostgreSQL instance.

### Clone the Repository

```bash
git clone https://github.com/dhruvL21/bookstore-api.git
cd bookstore-api
```

If the repository contains an additional nested `bookstore-api`
directory, enter that directory before continuing.

Run all subsequent commands from the directory containing
`Dockerfile`, `requirements.txt`, and `docker-compose.yml`.

## Environment Variables

Create a `.env` file using `.env.example` as a reference.

```env
DB_HOST=localhost
DB_PORT=5432
POSTGRES_USER=postgres
POSTGRES_PASSWORD=your_password
POSTGRES_DB=bookstore
```

Set `DB_PORT` to the actual port of your local PostgreSQL instance.

Never commit `.env` or real database credentials to GitHub.

| Variable              | Description                |
| --------------------- | -------------------------- |
| `DB_HOST`           | PostgreSQL hostname        |
| `DB_PORT`           | PostgreSQL connection port |
| `POSTGRES_USER`     | Database username          |
| `POSTGRES_PASSWORD` | Database password          |
| `POSTGRES_DB`       | Database name              |

## Running Locally

### Option 1: Python Virtual Environment

Create a virtual environment:

```powershell
py -3.12 -m venv .venv
```

Activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

Create the PostgreSQL database if it does not already exist.

```sql
CREATE DATABASE bookstore;
```

Start the FastAPI application:

```powershell
uvicorn app.main:app --reload
```

Open Swagger UI:

```text
http://localhost:8000/docs
```

The application automatically creates missing database tables
during startup.

### Option 2: Docker Compose

Start Docker Desktop and run:

```powershell
docker compose up --build -d
```

Docker Compose starts two services:

- FastAPI application container
- PostgreSQL database container

Check the running containers:

```powershell
docker compose ps
```

Open:

```text
http://localhost:8000/docs
```

### Docker Architecture

```text
         localhost:8000
                |
                v
        FastAPI Container
                |
             db:5432
                |
                v
       PostgreSQL Container
                |
                v
         postgres_data
            Volume
```

Docker Compose overrides the database hostname and port inside
the API container:

```yaml
environment:
  DB_HOST: db
  DB_PORT: 5432
```

The API communicates with PostgreSQL using the database service name
over Docker's internal network.

Database records are stored in a persistent named volume.

### Access PostgreSQL Inside Docker

```powershell
docker compose exec db psql -U postgres -d bookstore
```

Adjust the username and database name if you changed them in `.env`.

View database tables:

```sql
\dt
```

Retrieve book records:

```sql
SELECT * FROM books;
```

Exit the PostgreSQL shell:

```sql
\q
```

### Useful Docker Commands

| Command                        | Description                        |
| ------------------------------ | ---------------------------------- |
| `docker compose up -d`       | Start services in the background   |
| `docker compose up --build`  | Rebuild and start services         |
| `docker compose ps`          | List project containers            |
| `docker compose logs -f api` | View API logs                      |
| `docker compose logs -f db`  | View PostgreSQL logs               |
| `docker compose down`        | Stop and remove project containers |
| `docker images`              | List Docker images                 |
| `docker ps`                  | List running containers            |
| `docker volume ls`           | List Docker volumes                |

**Warning:** Running `docker compose down -v` also removes the database
volume and its stored records.

## Cloud Deployment

The application is deployed on Render using a Docker web service
and a managed PostgreSQL database.

### Deployment Architecture

```text
GitHub Repository
        |
        v
Render Docker Build
        |
        v
FastAPI Web Service
        |
        v
Render PostgreSQL
```

### Render Configuration

For a repository where the application is nested inside
`bookstore-api/`:

| Setting              | Value                        |
| -------------------- | ---------------------------- |
| Runtime              | Docker                       |
| Branch               | main                         |
| Root Directory       | Empty                        |
| Dockerfile Path      | `bookstore-api/Dockerfile` |
| Docker Build Context | `bookstore-api`            |
| Container Port       | 8000                         |
| Health Check Path    | `/health`                  |

If the application files are located directly in the repository root,
use `./Dockerfile` and `.` for the Dockerfile path and build context.

### Cloud Environment Variables

Configure the following variables in the Render web service:

```env
DB_HOST=your_render_internal_hostname
DB_PORT=5432
POSTGRES_USER=your_render_username
POSTGRES_PASSWORD=your_render_password
POSTGRES_DB=your_render_database
PORT=8000
```

The cloud API and PostgreSQL instance should be hosted in the same
Render region to support internal database connectivity.

The application uses the existing Dockerfile for cloud deployment.
Docker Compose is used for local development.

### Automated Deployment

When Render automatic deployment is enabled, changes pushed to
the connected GitHub branch trigger a new deployment.

```bash
git add .
git commit -m "Update application"
git push
```

## Environment Architecture

The same application code supports different execution environments
through environment-based configuration.

| Configuration | Local Python      | Docker Compose        | Render                   |
| ------------- | ----------------- | --------------------- | ------------------------ |
| Database host | localhost         | db                    | Render internal hostname |
| Database port | Local server port | 5432                  | 5432                     |
| Configuration | `.env`          | Environment overrides | Render variables         |
| API URL       | localhost:8000    | localhost:8000        | Public HTTPS URL         |

This allows the application to move between environments without
modifying its database access or business logic.

## Engineering Principles

The project follows the following principles:

- **Separation of Concerns:** API routes, database operations,
  configuration, models, and schemas are separated.
- **Single Responsibility Principle:** Each module has one primary
  responsibility.
- **DRY:** Common dependencies and database operations are reused.
- **KISS:** The implementation avoids unnecessary complexity.
- **YAGNI:** Additional layers are introduced only when required.
- **Dependency Injection:** FastAPI dependencies manage database
  sessions.
- **Configuration Management:** Environment variables are used instead
  of hardcoded credentials.
- **Modularity:** Individual components can be extended independently.

## Challenges Solved

| Challenge                        | Solution                                                     |
| -------------------------------- | ------------------------------------------------------------ |
| Docker engine connection failure | Started and verified Docker Desktop                          |
| Missing PostgreSQL tables        | Identified the correct database instance and connection port |
| Port conflicts                   | Inspected running containers and freed occupied host ports   |
| Database connection refused      | Configured the correct internal Docker database port         |
| Docker Compose validation error  | Corrected YAML hierarchy and indentation                     |
| Missing Compose configuration    | Executed commands from the correct project directory         |
| Separate PostgreSQL instances    | Distinguished local, containerized, and cloud databases      |
| Docker build context error       | Corrected the Render Docker build context                    |
| Cloud service connectivity       | Verified deployment configuration and API availability       |

## Learning Outcomes

This project provided practical experience with:

- REST API design and development.
- Clean Python project organization.
- SQLAlchemy ORM and database transactions.
- Pydantic validation.
- Dependency injection.
- PostgreSQL configuration.
- Docker images, containers, networks, and volumes.
- Docker Compose orchestration.
- Environment management.
- Debugging backend and deployment issues.
- Git and GitHub workflows.
- Cloud infrastructure and managed databases.
- Public API deployment.

## Current Limitations

This project is intended for learning and demonstration.

- Authentication and authorization are not implemented.
- Automated tests are not yet included.
- Database migrations are not yet managed through Alembic.
- The health endpoint verifies API availability but does not directly
  verify PostgreSQL connectivity.
- Public API endpoints should only contain demonstration data.
- Render free-tier services may experience cold starts and database
  expiration limits.

## Future Enhancements

- [ ] JWT authentication and authorization
- [ ] Book search and filtering
- [ ] Pagination
- [ ] Partial updates using PATCH
- [ ] Alembic database migrations
- [ ] Unit and integration testing with Pytest
- [ ] Structured application logging
- [ ] API rate limiting
- [ ] GitHub Actions CI/CD
- [ ] MCP server integration
- [ ] AI-powered book recommendations
- [ ] Semantic search using embeddings and vector databases
- [ ] LangGraph agent integration

## Project Status

- [X] Project architecture
- [X] FastAPI CRUD development
- [X] PostgreSQL integration
- [X] Local API testing
- [X] Docker containerization
- [X] Docker Compose configuration
- [X] GitHub integration
- [X] Cloud PostgreSQL setup
- [X] Render deployment
- [X] Cloud CRUD testing

## Author

**Dhruv Mahesh Lukhi**

GitHub: [dhruvL21](https://github.com/dhruvL21)

Built as part of a hands-on learning journey in backend development,
software architecture, containerization, cloud deployment, and
Generative AI engineering.
