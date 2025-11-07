from flask_sqlalchemy import SQLAlchemy

# Central shared SQLAlchemy instance to avoid circular imports
db = SQLAlchemy()
