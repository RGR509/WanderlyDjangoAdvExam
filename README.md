# Wanderly

**Discover destinations. Plan adventures. Travel together.**

Wanderly is a Django-based travel platform designed to help users discover interesting destinations, plan trips, share travel experiences, and connect with other travelers.

The platform provides destination exploration, user profiles, favourite destinations, reviews, trip management, and a community section where users can discover and join public trips.

---

## Features

### Accounts
- User registration, login, and logout.
- Custom user model with additional travel-related profile information.
- Profile viewing and editing.
- Profile pictures and personal biographies.
- Travel preferences and experience levels.
- Favourite destinations.

### Destinations
- Browse available travel destinations.
- View detailed destination information.
- Explore destinations by category.
- View destination difficulty, distance, and duration.
- Add destinations to favourites.

### Reviews
- Write reviews for destinations.
- Rate destinations from 0 to 5.
- View reviews written by other users.
- Display destination ratings.

### Trips
- Create and manage trips.
- Add multiple destinations to a trip.
- Allow multiple travelers to participate in a trip.
- Set trip dates, status, and budget.
- View personal trips.

### Community
- Browse public trips.
- Join public trips.
- Discover other travelers.
- View suggested user profiles.

### REST API
Wanderly includes a REST API built with Django REST Framework.

Available API sections:

| Endpoint | Description |
|---|---|
| `/api/users/` | List users |
| `/api/users/<id>/` | View a user |
| `/api/register/` | Register a user |
| `/api/destinations/` | List and create destinations |
| `/api/destinations/<id>/` | Retrieve, update, or delete a destination |
| `/api/reviews/` | List and create reviews |
| `/api/reviews/<id>/` | Retrieve, update, or delete a review |
| `/api/trips/` | List and create trips |
| `/api/trips/<id>/` | Retrieve, update, or delete a trip |

Some API operations require authentication or appropriate permissions.

---

## Technologies Used

- **Python** – Main programming language.
- **Django** – Web framework.
- **Django REST Framework** – REST API development.
- **PostgreSQL** – Relational database.
- **HTML5** – Page structure.
- **CSS3** – Styling and responsive layouts.
- **Django Templates** – Dynamic page rendering.

---

## Project Structure

```text
DjangoProject2/
│
├── accounts/
│   ├── migrations/
│   ├── templates/
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   ├── serializers.py
│   ├── api_views.py
│   ├── api_urls.py
│   └── tests.py
│
├── destinations/
│   ├── migrations/
│   ├── templates/
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   ├── serializers.py
│   ├── api_views.py
│   ├── api_urls.py
│   └── tests.py
│
├── reviews/
│   ├── migrations/
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   ├── serializers.py
│   ├── api_views.py
│   ├── api_urls.py
│   └── tests.py
│
├── trips/
│   ├── migrations/
│   ├── templates/
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   ├── serializers.py
│   ├── api_views.py
│   ├── api_urls.py
│   └── tests.py
│
├── community/
│   ├── migrations/
│   ├── templates/
│   ├── views.py
│   ├── services.py
│   ├── signals.py
│   ├── apps.py
│   └── tests.py
│
├── WanderlyWebExam/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── templates/
├── static/
├── media/
├── .env.example
├── .gitignore
├── manage.py
├── requirements.txt
└── README.md
```

---

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd DjangoProject2
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root, next to `manage.py`.

Use `.env.example` as a template:

```dotenv
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost

DB_NAME=wanderly_webexam_db
DB_USER=postgres
DB_PASSWORD=your-database-password
DB_HOST=127.0.0.1
DB_PORT=5432
```

Replace the placeholder values with your own configuration.

**Important:** Never upload your real `.env` file or expose your secret key and database credentials.

### 5. Configure PostgreSQL

Make sure PostgreSQL is installed and running.

Create a database matching the `DB_NAME` value in your `.env` file.

For example:

```sql
CREATE DATABASE wanderly_webexam_db;
```

### 6. Apply migrations

```bash
python manage.py migrate
```

### 7. Create an administrator account

```bash
python manage.py createsuperuser
```

### 8. Start the development server

```bash
python manage.py runserver
```

Open the application:

```text
http://127.0.0.1:8000/
```

---

## Running Tests

Run all application tests:

```bash
python manage.py test
```

Run tests for an individual application:

```bash
python manage.py test accounts
python manage.py test destinations
python manage.py test reviews
python manage.py test trips
python manage.py test community
```

Check the project configuration:

```bash
python manage.py check
```

---

## REST API

The API is accessible under the `/api/` URL prefix.

The browsable Django REST Framework interface can be used to inspect API responses and test supported requests.

For authentication through the browsable API, the project also provides:

```text
/api-auth/
```

### Example: Retrieve destinations

```http
GET /api/destinations/
```

### Example: Retrieve a destination

```http
GET /api/destinations/1/
```

### Example: Create a review

```http
POST /api/reviews/
Content-Type: application/json
```

```json
{
    "destination": 1,
    "rating": 5,
    "comment": "An amazing destination!"
}
```

The authenticated user is assigned automatically as the review author.

---

## Environment and Configuration

The project uses environment variables to separate sensitive configuration from application code.

The `.env` file should contain local configuration and must remain excluded from version control.

The `.env.example` file provides the configuration structure required to set up the application.

---

## License

This project was developed as an educational Django individual project.

