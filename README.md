# YourSpace (Django + DRF)

YourSpace is a small, ad-free social media app built with Django and Django REST Framework. Users can post, like, and view profiles. It includes a simple HTML frontend that talks to the API.


---

## Features

- JWT authentication (SimpleJWT) plus session login for the web pages
- Create, edit and delete posts (owner-only permissions)
- Like / unlike posts (one like per user per post, enforced by the database)
- Public feed with pagination
- User profiles with post and like counts
- `/api/me/` endpoint for the logged-in user
- Automated tests for permissions and likes

## Tech Stack

Python 3, Django, Django REST Framework, SimpleJWT, SQLite, Git/GitHub

## Run it locally

```bash
git clone https://github.com/TytheITGuy/portfolio-social-media.git
cd portfolio-social-media
python -m venv venv
venv\Scripts\activate        # Windows (use: source venv/bin/activate on Mac/Linux)
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Environment variables (optional locally):

| Variable     | Purpose                                    |
|--------------|--------------------------------------------|
| `SECRET_KEY` | Django secret key (set this in production) |
| `DEBUG`      | Set to `True` for local development        |

## API Endpoints

| Method | URL | Auth | Description |
|--------|-----|------|-------------|
| POST | `/api/token/` | No | Get access and refresh tokens |
| POST | `/api/token/refresh/` | No | Refresh an access token |
| GET | `/api/posts/` | No | List posts (paginated, newest first) |
| GET | `/api/posts/?username=alice` | No | Posts by one user |
| POST | `/api/posts/` | Yes | Create a post |
| PATCH / DELETE | `/api/posts/<id>/` | Owner | Edit or delete your post |
| POST | `/api/posts/<id>/like/` | Yes | Like a post |
| DELETE | `/api/posts/<id>/unlike/` | Yes | Remove your like |
| GET | `/api/profiles/<username>/` | No | Profile with post and like counts |
| GET | `/api/me/` | Yes | Current user info |

Use a token with: `Authorization: Bearer <access token>`

## Tests

```bash
python manage.py test
```

Covers who can create, edit and delete posts, and the like/unlike rules.

## What I learned

- Designing permissions so only a post's owner can change it
- Using a database constraint to prevent duplicate likes
- Securing a project: environment variables for secrets, escaping user content to prevent XSS
- Writing API tests with Django's `APITestCase`