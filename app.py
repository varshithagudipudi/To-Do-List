from flask import Flask,render_template, request, redirect, url_for
from datetime import datetime
from models import db, Task

app = Flask(__name__)

# Configure database
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tasks.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False


# Initialize db with app
db.init_app(app)


# Create tables before first request
with app.app_context():
    db.create_all()


# Home route - display all tasks
@app.route('/')
def index():
    tasks = Task.query.order_by(Task.created_at.desc()).all()
    return render_template('index.html', tasks=tasks)


# Add new task
@app.route('/add', methods=['POST'])
def add_task():
    title = request.form.get('title')
    due_date_str = request.form.get('due_date')
    priority = request.form.get('priority')

    # Convert due_date string to datetime if provided
    due_date = datetime.strptime(due_date_str, "%Y-%m-%d") if due_date_str else None

    new_task = Task(title=title, due_date=due_date, priority=priority)
    db.session.add(new_task)
    db.session.commit()
    return redirect(url_for('index'))

# Toggle completion
@app.route('/complete/<int:task_id>', methods=['POST'])
def complete_task(task_id):
    task = Task.query.get(task_id)
    if task:
        task.completed = not task.completed
        db.session.commit()
    return redirect(url_for('index'))

# Delete task
@app.route('/delete/<int:task_id>', methods=['POST'])
def delete_task(task_id):
    task = Task.query.get(task_id)
    if task:
        db.session.delete(task)
        db.session.commit()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)