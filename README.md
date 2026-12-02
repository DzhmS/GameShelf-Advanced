# GameShelf Advanced

GameShelf Advanced is a Django web application for discovering, organizing, and reviewing video games. Users can browse games, write reviews, manage personal game collections, and customize their profiles.

The application was developed as an educational exam project for the **SoftUni Python Web — Django Advanced** course.

**Live Application:** https://gameshelf-advanced-production.up.railway.app/

**GitHub Repository:** https://github.com/DzhmS/GameShelf-Advanced

## Features

### Games and Platforms
- Browse games and view detailed information.
- Search, filter, and sort game listings.
- Manage games, genres, and gaming platforms with appropriate permissions.
- Upload and display game images.
- View reviews associated with individual games.

### User Accounts
- User registration, login, and logout.
- Custom Django user model.
- User profiles with editable information and profile pictures.
- Authentication and permission-based access control.

### Reviews
- Write reviews and rate games.
- Edit and delete reviews according to ownership and permissions.
- Display game ratings using custom template functionality.

### Personal Game Collections
- Create personal game collections.
- Add games to collections.
- Edit and delete owned collections.
- Prevent unauthorized access to other users' collections.

### Administration
- Django Admin interface.
- Two permission groups: **Editors** and **Moderators**.
- Automated group configuration through a custom Django management command.

### REST API
- Retrieve game listings and individual game details.
- Retrieve and create personal game collections.
- Authentication and ownership restrictions for collection endpoints.

### Asynchronous Processing
- Redis as the message broker.
- Celery for background task processing.
- Asynchronous welcome email task triggered during registration.

The current email configuration uses Django's console email backend. Email content is written to the Celery worker logs rather than delivered to a real mailbox.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming language |
| Django 5.2 | Web framework |
| Django REST Framework | REST API |
| PostgreSQL | Relational database |
| Celery | Background task processing |
| Redis | Celery message broker |
| Gunicorn | Production WSGI server |
| WhiteNoise | Static file serving |
| django-storages and boto3 | S3-compatible media storage |
| Railway | Cloud hosting |
| HTML, CSS and Bootstrap | Responsive user interface |
| Git and GitHub | Version control |

Local development uses Python 3.11.9. The Railway deployment uses a separately managed Linux Python environment.

## Django Applications

The project contains five custom Django applications:

| Application | Responsibility |
|---|---|
| `accounts` | Custom users, authentication and profiles |
| `games` | Games and genres |
| `platforms` | Gaming platforms |
| `reviews` | Game ratings and reviews |
| `game_collections` | Personal game collections |

## Main Database Models

The project includes the following models:

- `AppUser` — extended Django user model.
- `Game` — video game information.
- `Genre` — game genre.
- `Platform` — gaming platform.
- `Review` — rating and review associated with a game and an author.
- `GameCollection` — user-owned collection of games.

The models use foreign-key and many-to-many relationships.

## Installation and Local Setup

### 1. Clone the repository

```bash
git clone https://github.com/DzhmS/GameShelf-Advanced.git
cd GameShelf-Advanced
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
```

On Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

On Linux or macOS:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure PostgreSQL

Create a PostgreSQL database and user with the necessary schema permissions.

For the local development setup, PostgreSQL 16 runs in Docker and is accessible through host port `5433`.

Database credentials must be stored in environment variables, not directly in source code.

### 5. Configure environment variables

Copy `.env.example` to `.env` and customize the values.

Example local configuration:

```dotenv
SECRET_KEY=replace-with-a-secure-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

DB_NAME=gameshelf_advanced
DB_USER=gameshelf_user
DB_PASSWORD=replace-with-your-database-password
DB_HOST=localhost
DB_PORT=5433

CELERY_BROKER_URL=redis://localhost:6379/0
USE_S3_STORAGE=False
```

The database and Redis services must be running before starting the related application components.

Never commit the `.env` file or real credentials.

### 6. Apply migrations

```bash
python manage.py migrate
```

### 7. Configure permission groups

```bash
python manage.py setup_groups
```

This command configures the Editors and Moderators groups and their permissions.

### 8. Create an administrator

```bash
python manage.py createsuperuser
```

### 9. Start the development server

```bash
python manage.py runserver
```

Open the application at:

http://127.0.0.1:8000/

The database can initially be empty. An administrator can create games, genres, and platforms through Django Admin.

## Redis and Celery

Start a Redis instance before running Celery.

For local development on Windows, the worker can be started using:

```powershell
celery -A gameshelf worker --loglevel=info --pool=solo
```

The production Celery worker runs as a separate Railway service using:

```bash
celery -A gameshelf worker --loglevel=info --concurrency=1
```

The application queues a welcome email task after user registration. Redis handles the message transfer, and Celery executes the task in the background.

## REST API

The following endpoints are available:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/games/` | List games |
| GET | `/api/games/<id>/` | Retrieve a specific game |
| GET | `/api/collections/` | List the authenticated user's collections |
| POST | `/api/collections/` | Create a collection for the authenticated user |

Collection endpoints require authentication. The collection list is restricted to the current user's records.

The project does not define a separate `/api/` index page; API endpoints are accessed directly.

## Main Web Pages

| Page | URL |
|---|---|
| Home | `/` |
| Games | `/games/` |
| Game detail | `/games/<id>/` |
| Genres | `/games/genres/` |
| Platforms | `/platforms/` |
| Reviews | `/reviews/` |
| Collections | `/collections/` |
| Register | `/accounts/register/` |
| Login | `/accounts/login/` |
| Profile | `/accounts/profile/` |
| Django Admin | `/admin/` |

Some pages and actions require authentication or specific permissions.

## Validation and Permissions

The project uses customized Django forms with field validation, widgets, labels, help texts, and error messages.

Selected validation and security features include:

- Game title validation.
- Release date validation.
- Genre and platform name constraints.
- Review rating and comment validation.
- Custom user registration validation.
- Permission checks for game management.
- Ownership restrictions for reviews and collections.
- CSRF protection.
- Access control for protected views.
- Confirmation pages for deletion operations.

The Editors group manages permitted game operations, while Moderators have permissions for review moderation.

## Custom Templates

The project uses a shared base template, reusable layout components, responsive Bootstrap styling, custom template functionality, and customized error pages.

Custom pages include:

- `404.html` — Not Found.
- `500.html` — Internal Server Error.

## Automated Testing

Run the test suite with:

```bash
python manage.py test
```

The project contains **31 automated tests** covering application behavior, including authentication, permissions, forms, API functionality, and management commands.

Run Django's configuration checks with:

```bash
python manage.py check
```

For production security checks:

```bash
python manage.py check --deploy
```

## Production Deployment

GameShelf Advanced is deployed on Railway.

The production architecture consists of:

- Django Web Service running Gunicorn.
- PostgreSQL database.
- Redis service.
- Separate Celery Worker service.
- Railway Storage Bucket for uploaded media.
- WhiteNoise for static file delivery.

### Production Environment

The Railway deployment uses environment variables for:

```dotenv
DEBUG=False
SECRET_KEY=<production-secret>
ALLOWED_HOSTS=<production-domain>
CSRF_TRUSTED_ORIGINS=<https-production-origin>

DB_NAME=<database-name>
DB_USER=<database-user>
DB_PASSWORD=<database-password>
DB_HOST=<database-host>
DB_PORT=<database-port>

CELERY_BROKER_URL=<redis-connection-url>

USE_S3_STORAGE=True
AWS_STORAGE_BUCKET_NAME=<bucket-name>
AWS_ACCESS_KEY_ID=<access-key>
AWS_SECRET_ACCESS_KEY=<secret-key>
AWS_S3_REGION_NAME=<bucket-region>
AWS_S3_ENDPOINT_URL=<bucket-endpoint>
```

Real values are configured securely in Railway and are not included in the repository.

### Build Command

```bash
python manage.py collectstatic --noinput
```

### Pre-Deploy Command

```bash
python manage.py migrate --noinput && python manage.py setup_groups
```

### Web Start Command

```bash
gunicorn gameshelf.wsgi:application --bind 0.0.0.0:$PORT
```

### Celery Worker Start Command

```bash
celery -A gameshelf worker --loglevel=info --concurrency=1
```

The application uses HTTPS, secure session and CSRF cookies, and environment-based production security settings.

Uploaded game images and profile pictures are stored separately from static files using S3-compatible object storage.

## Project Status

The production application has been tested for:

- User registration and authentication.
- Game browsing and management.
- Review creation and editing.
- Personal game collections.
- REST API access.
- Permission restrictions.
- Asynchronous Celery task processing.
- Media uploads and image display.
- Custom error pages.

## Educational Purpose

GameShelf Advanced was created as an individual educational project for the SoftUni Django Advanced course.

The project is intended to demonstrate Django development, relational database design, authentication, authorization, REST APIs, asynchronous processing, testing, and cloud deployment.