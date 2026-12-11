# Little Lemon Restaurant API (Django + DRF)

A backend REST API for a restaurant menu system, built with Django and Django REST Framework. This was my capstone project for Meta's Back-End Developer Professional Certificate on Coursera, extended with my own tests and structure.

## Features
- RESTful endpoints to list and retrieve menu items
- Token-based authentication (DRF's built-in token auth) protecting write access
- A simple protected endpoint to demonstrate authenticated-only access
- Admin panel support for managing menu data
- Unit tests covering the Menu model and API endpoints
- A `Booking` model is defined in the schema as a planned next step for reservation support

## Tech Stack
- Python 3, Django, Django REST Framework
- Token Authentication (DRF)
- SQLite (development)
- Git / GitHub

## API Endpoints
- `GET /menu/` — list all menu items
- `GET /menu/<id>/` — retrieve a single menu item
- `GET/POST /message/` — example endpoint demonstrating protected access
- `POST /api-token-auth/` — obtain an auth token for a user

## Setup
1. Clone the repo and `cd` into it
2. Create a virtual environment and install dependencies
3. Run migrations: `python manage.py migrate`
4. Start the server: `python manage.py runserver`

