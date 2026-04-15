# FastAPI Large Scale Boilerplate

A production-oriented FastAPI monolithic folder structure for large-scale applications.

This repository demonstrates a clean, layered architecture for building maintainable backend systems with FastAPI, SQLAlchemy, PostgreSQL, Alembic, and Pydantic. It is designed to keep business logic, data access, API handling, and shared utilities separated so the codebase stays scalable as the application grows.

## Features

* FastAPI-based REST API with typed request and response models
* JWT authentication with OAuth2 support
* SQLAlchemy ORM with PostgreSQL integration
* Alembic migrations for schema versioning
* CRUD flows with pagination, filtering, and sorting
* Blog module with:

  * create, read, update, delete
  * like and unlike
  * comments with single-level replies
* Environment-based configuration using Pydantic
* Pytest test scaffolding
* Interactive API documentation with Swagger UI and ReDoc
* Modular folder structure suited for large applications

## Tech Stack

* **Framework:** FastAPI
* **Database:** PostgreSQL
* **ORM:** SQLAlchemy
* **Migrations:** Alembic
* **Authentication:** OAuth2 / JWT
* **Configuration:** Pydantic + dotenv
* **Testing:** Pytest

## Project Structure

The project follows a layered architecture:

* `controller` handles HTTP requests and responses
* `dto` defines request and response schemas
* `service` contains business logic
* `dao` handles database access
* `security` manages authentication, tokens, and password utilities
* `config` stores application-wide settings
* `utils` contains reusable helper functions

### Folder Tree

```text
.
├── app
│   ├── api
│   │   ├── api_router.py
│   │   ├── controller
│   │   │   ├── blog
│   │   │   │   └── blog_controller.py
│   │   │   ├── comment
│   │   │   │   └── comment_controller.py
│   │   │   ├── like
│   │   │   │   └── like_controller.py
│   │   │   ├── token
│   │   │   │   └── token_controller.py
│   │   │   └── users
│   │   │       └── user_controller.py
│   │   └── dto
│   │       ├── blog
│   │       │   └── schema.py
│   │       ├── comment
│   │       │   └── schema.py
│   │       ├── common
│   │       │   └── response.py
│   │       ├── like
│   │       │   └── schema.py
│   │       ├── token
│   │       │   └── schema.py
│   │       └── users
│   │           └── schema.py
│   ├── client
│   │   └── mail
│   │       └── send_mail_client.py
│   ├── config
│   │   ├── app_config.py
│   │   ├── database.py
│   │   ├── logging.py
│   │   └── mail_config.py
│   ├── dao
│   │   ├── blog
│   │   │   └── blog_dao.py
│   │   ├── comment
│   │   │   └── comment_dao.py
│   │   ├── like
│   │   │   └── like_dao.py
│   │   ├── token
│   │   │   └── token_dao.py
│   │   └── users
│   │       └── user_dao.py
│   ├── enum
│   │   └── constants.py
│   ├── exception
│   │   └── handlers.py
│   ├── handler
│   ├── models
│   │   ├── common
│   │   │   └── base_declarative_model.py
│   │   ├── blog
│   │   │   └── blog_model.py
│   │   ├── comment
│   │   │   └── comment_model.py
│   │   ├── like
│   │   │   └── like_model.py
│   │   ├── token
│   │   │   ├── blacklist_token_model.py
│   │   │   └── password_reset_token_model.py
│   │   └── users
│   │       └── user_model.py
│   ├── requests
│   ├── security
│   │   ├── auth
│   │   │   ├── oauth2.py
│   │   │   └── token_management.py
│   │   └── password
│   │       └── hashing.py
│   ├── service
│   │   ├── blog
│   │   │   └── blog_service.py
│   │   ├── comment
│   │   │   └── comment_service.py
│   │   ├── like
│   │   │   └── like_service.py
│   │   ├── token
│   │   │   └── refresh_token_service.py
│   │   └── users
│   │       └── user_service.py
│   ├── utils
│   │   ├── util_functions.py
│   │   └── validations.py
│   └── vo
├── main.py
├── requirements.txt
└── test
```

## Root Level

### `app/`

Main application package. All runtime back end code lives here.

### `main.py`

Application entry point. Creates the FastAPI app, registers middleware and exception handlers, and includes the central API router.

### `requirements.txt`

Project dependency list used to install the Python packages required by the application.

### `test/`

Test suite for API behavior, authentication utilities, and regression coverage.

## API Layer

### `app/api/`

Contains the HTTP-facing layer of the application.

### `app/api/api_router.py`

Central router aggregator. It imports and combines all feature routers so `main.py` only needs to include one router.

### `app/api/controller/`

Contains route handlers grouped by business domain. Controllers should:

* define endpoints and route metadata
* parse validated request data from DTOs
* call service-layer methods
* avoid embedding business logic directly

### Example: `app/api/controller/blog/blog_controller.py`

Blog-related endpoints such as create, update, and fetch blog details.

## DTO Layer

### `app/api/dto/`

Contains Data Transfer Objects used for request validation and response serialization.

### Example: `app/api/dto/blog/schema.py`

Pydantic models for blog requests and blog responses.

## Client Layer

### `app/client/`

Contains integrations with external systems and third-party services.

### Example: `app/client/mail/send_mail_client.py`

Email sending helper and email template builder. This is where outbound mail integration logic should live.

## Configuration Layer

### `app/config/`

Contains app-wide configuration and infrastructure setup.

### Example: `app/config/app_config.py`

Loads environment variables and exposes strongly typed application settings.

### `app/config/database.py`

Creates SQLAlchemy engines, session factories, the shared declarative base, and the `get_db` dependency.

### `app/config/logging.py`

Configures application logging and exposes helper access to the shared logger.

### `app/config/mail_config.py`

Builds the mail configuration object used by the mail client.

## DAO Layer

### `app/dao/`

Contains data access objects grouped by domain. DAO modules should:

* talk directly to the database
* execute queries and persistence operations
* remain focused on storage concerns
* avoid business orchestration

### Example: `app/dao/blog/blog_dao.py`

Database operations for blog records.

## Shared Support Packages

### `app/enum/constants.py`

Centralized string constants and reusable message values used across controllers, services, and utilities.

### `app/exception/handlers.py`

Registers global FastAPI exception handlers and formats errors into the shared API response shape.

### `app/handler/`

Reserved for reusable processing flows or orchestration helpers that do not fit cleanly into controller, service, or DAO layers.

### `app/models/`

Contains SQLAlchemy ORM models grouped by domain so the persistence layer matches the rest of the module-wise architecture.

### `app/models/common/base_declarative_model.py`

Shared SQLAlchemy model mixins and common base fields such as audit timestamps or user tracking columns.

### `app/models/blog/blog_model.py`

ORM model for the blog table and its relationships to users, likes, and comments.

### `app/requests/`

Reserved for operation-specific request models if the project later needs internal request objects beyond public API DTOs.

### `app/vo/`

Reserved for value objects or internal response objects used in domain logic.

## Security Layer

### `app/security/`

Contains authentication and password-related utilities.

## Service Layer

### `app/service/`

Contains business logic grouped by domain. Service modules should:

* coordinate validation and business rules
* call DAO functions and other helpers
* keep controllers thin
* return API-ready results without handling raw HTTP routing

### Example: `app/service/blog/blog_service.py`

Business logic for blog creation, update, and retrieval.

## Utilities

### `app/utils/`

Contains reusable helper functions that are not tied to a single domain.

### Example: `app/utils/validations.py`

Validation helpers for email, password, contact number, and other shared input rules.

## Environment Setup

To run this project locally, create and activate a Python virtual environment and install the required dependencies.

### 1. Clone the repository

### 2. Create and activate a virtual environment

#### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

#### Windows (CMD)

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up environment variables

Create a `.env` file in the project root directory as described in `.sample-env`.

Example:

```bash
DATABASE_URL=postgresql+asyncpg://user:password@localhost/dbname
SECRET_KEY=your_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

## Alembic Configuration

This project uses Alembic with async SQLAlchemy support for schema migrations.

### Initialize Alembic

```bash
alembic init alembic
```

### Update configuration

Edit `alembic.ini` and `env.py` to use your database URL and async engine.

### Create a migration revision

```bash
alembic revision --autogenerate -m "Initial migration"
```

### Apply migrations

```bash
alembic upgrade head
```

> Use Alembic only when your virtual environment is activated and your database is running.

## Run the Project

Start the FastAPI server with:

```bash
uvicorn main:app --reload
```
