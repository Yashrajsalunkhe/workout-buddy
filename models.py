from db import db
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash


class Muscle(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    exercises = db.relationship('Exercise', backref='muscle', lazy=True)

    def __repr__(self):
        return f'<Muscle {self.name}>'


class Exercise(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    steps = db.Column(db.Text)
    video_url = db.Column(db.String(500))
    image_url = db.Column(db.String(500))
    muscle_id = db.Column(db.Integer, db.ForeignKey('muscle.id'), nullable=False)

    def __repr__(self):
        return f'<Exercise {self.name}>'


# New models for a more complete fitness app
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(200), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    workouts = db.relationship('Workout', backref='owner', lazy=True)
    logs = db.relationship('WorkoutLog', backref='user', lazy=True)

    def set_password(self, password: str):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password: str) -> bool:
        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f'<User {self.username}>'


class Workout(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    # Optional: store exercises as a simple comma-separated list of exercise IDs for now
    exercise_ids = db.Column(db.String(300))
    logs = db.relationship('WorkoutLog', backref='workout', lazy=True)

    def __repr__(self):
        return f'<Workout {self.name}>'


class WorkoutLog(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    workout_id = db.Column(db.Integer, db.ForeignKey('workout.id'))
    date = db.Column(db.DateTime, default=datetime.utcnow)
    notes = db.Column(db.Text)
    duration_minutes = db.Column(db.Integer)

    def __repr__(self):
        return f'<WorkoutLog {self.id} user={self.user_id}>'

