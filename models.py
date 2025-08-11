from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

# Create a database instance
db = SQLAlchemy()

class Task(db.Model):
    __tablename__ = 'tasks'

    id = db.Column(db.Integer, primary_key=True)                # Unique task ID
    title = db.Column(db.String(200), nullable=False)           # Task title
    completed = db.Column(db.Boolean, default=False)            # Task status
    created_at = db.Column(db.DateTime, default=datetime.utcnow) # Timestamp when created
    due_date = db.Column(db.DateTime, nullable=True)            # Optional due date
    priority = db.Column(db.String(10), nullable=True)          # Optional: 'Low', 'Medium', 'High'

    def __repr__(self):
        return f"<Task {self.id} - {self.title} - Completed: {self.completed}>"
