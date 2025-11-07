import os
import sys
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, session
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
from db import db
from dotenv import load_dotenv
import re

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///workoutbuddy.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

# Import models after db is initialized
from models import Muscle, Exercise, User, Workout, WorkoutLog


# Simple helper to get current user from session (keeps dependency surface small)
def get_current_user():
    user_id = session.get('user_id')
    if not user_id:
        return None
    return User.query.get(user_id)


@app.context_processor
def inject_user():
    return dict(current_user=get_current_user())

def youtube_url_to_embed(url):
    """Convert YouTube watch URL to embed URL"""
    if 'youtube.com/watch' in url:
        video_id = url.split('v=')[1].split('&')[0]
        return f"https://www.youtube.com/embed/{video_id}"
    elif 'youtu.be/' in url:
        video_id = url.split('youtu.be/')[1].split('?')[0]
        return f"https://www.youtube.com/embed/{video_id}"
    return url

# Make function available in templates
app.jinja_env.globals.update(youtube_url_to_embed=youtube_url_to_embed)

@app.route('/')
def index():
    muscles = Muscle.query.all()
    return render_template('index.html', muscles=muscles)

@app.route('/muscle/<int:muscle_id>')
def muscle(muscle_id):
    muscle = Muscle.query.get_or_404(muscle_id)
    exercises = Exercise.query.filter_by(muscle_id=muscle_id).all()
    return render_template('muscle.html', muscle=muscle, exercises=exercises)

@app.route('/exercise/<int:exercise_id>')
def exercise(exercise_id):
    exercise = Exercise.query.get_or_404(exercise_id)
    return render_template('exercise.html', exercise=exercise)

@app.route('/search')
def search():
    query = request.args.get('q', '')
    if query:
        exercises = Exercise.query.filter(
            (Exercise.name.contains(query)) | 
            (Exercise.description.contains(query))
        ).all()
    else:
        exercises = []
    return render_template('search.html', exercises=exercises, query=query)

@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        password = request.form.get('password')
        if password == os.getenv('ADMIN_PASSWORD'):
            session['admin'] = True
            flash('Login successful!', 'success')
            return redirect(url_for('admin_add_exercise'))
        else:
            flash('Invalid password!', 'error')
    return render_template('admin_login.html')

@app.route('/admin/add-exercise', methods=['GET', 'POST'])
def admin_add_exercise():
    if not session.get('admin'):
        return redirect(url_for('admin_login'))
    
    if request.method == 'POST':
        name = request.form.get('name')
        description = request.form.get('description')
        steps = request.form.get('steps')
        video_url = request.form.get('video_url')
        image_url = request.form.get('image_url')
        muscle_id = request.form.get('muscle_id')
        
        if name and description and steps and muscle_id:
            exercise = Exercise(
                name=name,
                description=description,
                steps=steps,
                video_url=video_url,
                image_url=image_url,
                muscle_id=int(muscle_id)
            )
            db.session.add(exercise)
            db.session.commit()
            flash('Exercise added successfully!', 'success')
            return redirect(url_for('admin_add_exercise'))
        else:
            flash('Please fill in all required fields!', 'error')
    
    muscles = Muscle.query.all()
    return render_template('admin_add.html', muscles=muscles)


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        if not username or not password:
            flash('Please provide username and password', 'error')
            return redirect(url_for('register'))
        if User.query.filter_by(username=username).first():
            flash('Username already taken', 'error')
            return redirect(url_for('register'))
        user = User(username=username)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        session['user_id'] = user.id
        flash('Registration successful', 'success')
        return redirect(url_for('index'))
    return render_template('register.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        user = User.query.filter_by(username=username).first()
        if user and user.check_password(password):
            session['user_id'] = user.id
            flash('Logged in successfully', 'success')
            return redirect(url_for('index'))
        flash('Invalid credentials', 'error')
        return redirect(url_for('login'))
    return render_template('login.html')


@app.route('/logout')
def logout():
    session.pop('user_id', None)
    flash('Logged out', 'success')
    return redirect(url_for('index'))


@app.route('/workouts')
def workouts_list():
    user = get_current_user()
    if user:
        public = Workout.query.filter((Workout.user_id == None) | (Workout.user_id == user.id)).all()
    else:
        public = Workout.query.filter_by(user_id=None).all()
    return render_template('workouts.html', workouts=public)


@app.route('/workouts/create', methods=['GET', 'POST'])
def create_workout():
    user = get_current_user()
    if not user:
        flash('You must be logged in to create workouts', 'error')
        return redirect(url_for('login'))
    if request.method == 'POST':
        name = request.form.get('name')
        description = request.form.get('description')
        exercise_ids = request.form.get('exercise_ids')  # comma-separated
        workout = Workout(name=name, description=description, user_id=user.id, exercise_ids=exercise_ids)
        db.session.add(workout)
        db.session.commit()
        flash('Workout created', 'success')
        return redirect(url_for('workouts_list'))
    exercises = Exercise.query.all()
    return render_template('create_workout.html', exercises=exercises)


@app.route('/workouts/<int:workout_id>/log', methods=['GET', 'POST'])
def log_workout(workout_id):
    user = get_current_user()
    if not user:
        flash('Please login to log workouts', 'error')
        return redirect(url_for('login'))
    workout = Workout.query.get_or_404(workout_id)
    if request.method == 'POST':
        notes = request.form.get('notes')
        duration = request.form.get('duration')
        wl = WorkoutLog(user_id=user.id, workout_id=workout.id, notes=notes, duration_minutes=int(duration) if duration else None)
        db.session.add(wl)
        db.session.commit()
        flash('Workout logged', 'success')
        return redirect(url_for('logs'))
    return render_template('log_workout.html', workout=workout)


@app.route('/logs')
def logs():
    user = get_current_user()
    if not user:
        flash('Please login to view logs', 'error')
        return redirect(url_for('login'))
    logs = WorkoutLog.query.filter_by(user_id=user.id).order_by(WorkoutLog.date.desc()).all()
    return render_template('logs.html', logs=logs)

@app.route('/api/exercises')
def api_exercises():
    exercises = Exercise.query.all()
    return jsonify([{
        'id': ex.id,
        'name': ex.name,
        'description': ex.description,
        'steps': ex.steps,
        'video_url': ex.video_url,
        'image_url': ex.image_url,
        'muscle_id': ex.muscle_id,
        'muscle_name': ex.muscle.name if ex.muscle else None
    } for ex in exercises])

def init_db():
    """Initialize the database"""
    with app.app_context():
        db.create_all()
        print("Database initialized successfully!")

def seed_db():
    """Seed the database with sample data"""
    with app.app_context():
        # Clear existing data
        db.drop_all()
        db.create_all()
        
        # Create muscles
        muscles_data = [
            {'name': 'Chest', 'description': 'Chest muscles including pectorals'},
            {'name': 'Back', 'description': 'Back muscles including lats and rhomboids'},
            {'name': 'Arms', 'description': 'Arm muscles including biceps and triceps'}
        ]
        
        muscles = []
        for muscle_data in muscles_data:
            muscle = Muscle(**muscle_data)
            db.session.add(muscle)
            muscles.append(muscle)
        
        db.session.flush()  # Get IDs
        
        # Create exercises
        exercises_data = [
            {
                'name': 'Push-ups',
                'description': 'Classic bodyweight chest exercise',
                'steps': '1. Start in plank position\n2. Lower body until chest nearly touches floor\n3. Push back up to starting position\n4. Repeat for desired reps',
                'video_url': 'https://www.youtube.com/watch?v=IODxDxX7oi4',
                'image_url': 'https://images.unsplash.com/photo-1571019613454-1cb2f99b2d8b?w=400',
                'muscle_id': muscles[0].id
            },
            {
                'name': 'Bench Press',
                'description': 'Classic barbell chest exercise',
                'steps': '1. Lie on bench with feet flat on floor\n2. Grip bar slightly wider than shoulders\n3. Lower bar to chest with control\n4. Press bar up to starting position',
                'video_url': 'https://www.youtube.com/watch?v=rT7DgCr-3pg',
                'image_url': 'https://images.unsplash.com/photo-1534258936925-c58bed479fcb?w=400',
                'muscle_id': muscles[0].id
            },
            {
                'name': 'Pull-ups',
                'description': 'Bodyweight back exercise',
                'steps': '1. Hang from bar with overhand grip\n2. Pull body up until chin clears bar\n3. Lower with control\n4. Repeat for desired reps',
                'video_url': 'https://www.youtube.com/watch?v=eGo4IYlbE5g',
                'image_url': 'https://images.unsplash.com/photo-1541534741688-6078c6bfb5c5?w=400',
                'muscle_id': muscles[1].id
            },
            {
                'name': 'Bent-over Rows',
                'description': 'Barbell back exercise',
                'steps': '1. Stand with feet hip-width apart\n2. Bend forward at hips, keep back straight\n3. Pull bar to lower chest\n4. Lower with control',
                'video_url': 'https://www.youtube.com/watch?v=9efkWcj-tlQ',
                'image_url': 'https://images.unsplash.com/photo-1571019613454-1cb2f99b2d8b?w=400',
                'muscle_id': muscles[1].id
            },
            {
                'name': 'Bicep Curls',
                'description': 'Classic bicep exercise',
                'steps': '1. Stand with dumbbells at sides\n2. Curl weights up to shoulders\n3. Squeeze biceps at top\n4. Lower with control',
                'video_url': 'https://www.youtube.com/watch?v=ykJmrZ5v0Oo',
                'image_url': 'https://images.unsplash.com/photo-1534258936925-c58bed479fcb?w=400',
                'muscle_id': muscles[2].id
            },
            {
                'name': 'Tricep Dips',
                'description': 'Bodyweight tricep exercise',
                'steps': '1. Sit on edge of bench\n2. Place hands beside hips\n3. Lower body by bending elbows\n4. Push back up to starting position',
                'video_url': 'https://www.youtube.com/watch?v=6kALZikXxLc',
                'image_url': 'https://images.unsplash.com/photo-1541534741688-6078c6bfb5c5?w=400',
                'muscle_id': muscles[2].id
            }
        ]
        
        for exercise_data in exercises_data:
            exercise = Exercise(**exercise_data)
            db.session.add(exercise)
        
        db.session.commit()

        # Create a demo user and sample workouts
        from models import User, Workout
        if not User.query.filter_by(username='demo').first():
            demo = User(username='demo')
            demo.set_password('demo123')
            db.session.add(demo)
            db.session.flush()
            # Create a simple workout referencing some existing exercises
            ex_ids = [str(e.id) for e in Exercise.query.limit(3).all()]
            w = Workout(name='Full Body Quick', description='A short full body routine', user_id=demo.id, exercise_ids=','.join(ex_ids))
            db.session.add(w)
        db.session.commit()
        print("Database seeded successfully!")

if __name__ == '__main__':
    if len(sys.argv) > 1:
        command = sys.argv[1]
        if command == 'init-db':
            init_db()
        elif command == 'seed-db':
            seed_db()
        else:
            print("Available commands: init-db, seed-db")
    else:
        app.run(debug=True)
