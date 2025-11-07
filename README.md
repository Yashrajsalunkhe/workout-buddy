# Workout Buddy

A MuscleWiki-style web application for tracking exercises and muscle groups.

## Setup

1. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Copy environment file and configure:
```bash
cp .env.example .env
# Edit .env with your SECRET_KEY and ADMIN_PASSWORD
```

4. Initialize the database:
```bash
python app.py init-db
```

5. Seed the database with sample data:
```bash
python app.py seed-db
```

6. Run the application:
```bash
python app.py
```

The app will be available at http://localhost:5000

## CLI Commands

- `python app.py init-db` - Initialize the database
- `python app.py seed-db` - Seed the database with sample data
- `python app.py` - Run the development server

## Features

- Browse muscle groups and exercises
- Search exercises by name/description
- Admin area to add new exercises (password protected)
- REST API at `/api/exercises`
- Responsive design with Bootstrap

## API Endpoints

- `GET /` - Home page with muscle groups
- `GET /muscle/<muscle_id>` - Exercises for a specific muscle
- `GET /exercise/<exercise_id>` - Exercise details
- `GET /search?q=query` - Search exercises
- `GET /admin/login` - Admin login page
- `POST /admin/login` - Admin login
- `GET /admin/add-exercise` - Add exercise form
- `POST /admin/add-exercise` - Create new exercise
- `GET /api/exercises` - JSON API for exercises
