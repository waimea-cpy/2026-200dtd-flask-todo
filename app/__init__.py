#===========================================================
# APP NAME HERE
# By YOUR NAME HERE
#===========================================================

from flask import Flask, request, session, render_template, flash, redirect, send_file, make_response
from werkzeug.security import generate_password_hash, check_password_hash
from dotenv import load_dotenv
from markupsafe import escape
from os import getenv
from io import BytesIO
import html
from app.helpers import *


# Create the app
app = Flask(__name__)


#===========================================================
# App Routes Handlers
#===========================================================

#-----------------------------------------------------------
# Tasks list on home page
#-----------------------------------------------------------
@app.get("/")
def show_all_tasks():
    with connect_db() as db:
        sql = """
            SELECT id, name, priority, complete
            FROM tasks
            WHERE complete=0
            ORDER BY priority ASC
        """
        params = ()
        tasks_to_do = db.execute(sql, params).fetchall()

        sql = """
            SELECT id, name, priority, complete
            FROM tasks
            WHERE complete=1
            ORDER BY priority ASC
        """
        params = ()
        tasks_done = db.execute(sql, params).fetchall()

        return render_template(
            "pages/task_list.jinja",
            tasks_to_do=tasks_to_do,
            tasks_done=tasks_done
        )

#-----------------------------------------------------------
# Set a task to done
#-----------------------------------------------------------
@app.get("/task/<int:id>/complete")
def complete_a_task(id):
    with connect_db() as db:
        sql = """
            UPDATE tasks
            SET complete=1
            WHERE id=?
        """
        params = (id,)
        db.execute(sql, params)

        return redirect("/")

#-----------------------------------------------------------
# Set a task to not done
#-----------------------------------------------------------
@app.get("/task/<int:id>/incomplete")
def incomplete_a_task(id):
    with connect_db() as db:
        sql = """
            UPDATE tasks
            SET complete=0
            WHERE id=?
        """
        params = (id,)
        db.execute(sql, params)

        return redirect("/")

#-----------------------------------------------------------
# Add a new task from the form
#-----------------------------------------------------------
@app.post("/task/new")
def add_a_task():
    taskName = request.form.get("name", None)
    taskPriority = request.form.get("priority", None)

    if not taskName or not taskPriority:
        flash("Missing form data - Could not add task", "error")
        return redirect("/")

    with connect_db() as db:
        sql = """
            INSERT INTO tasks (name, priority)
            VALUES (?, ?)
        """
        params = (taskName, taskPriority)
        db.execute(sql, params)

        return redirect("/")




# HTML STUFF ---------------------------------------------------------------------------------

#-----------------------------------------------------------
# Return an individual task
#-----------------------------------------------------------
@app.get("/task/<int:id>")
def show_a_task(id):
    with connect_db() as db:
        sql = """
            SELECT name, priority, complete, id
            FROM tasks
            WHERE id=?
        """
        params = (id,)
        task = db.execute(sql, params).fetchone()

        return render_template("partials/task.jinja", task=task)


#-----------------------------------------------------------
# Return an individual task edit form
#-----------------------------------------------------------
@app.get("/task/<int:id>/edit")
def edit_a_task(id):
    with connect_db() as db:
        sql = """
            SELECT name, priority, complete, id
            FROM tasks
            WHERE id=?
        """
        params = (id,)
        task = db.execute(sql, params).fetchone()

        return render_template("partials/task_form.jinja", task=task)


#-----------------------------------------------------------
# Update a single task
#-----------------------------------------------------------
@app.post("/task/<int:id>/update")
def update_a_task(id):
    taskName = request.form.get("name", None)
    taskPriority = request.form.get("priority", None)

    with connect_db() as db:
        sql = """
            UPDATE tasks
            SET name=?, priority=?
            WHERE id=?
        """
        params = (taskName, taskPriority, id,)
        db.execute(sql, params)

        sql = """
            SELECT name, priority, complete, id
            FROM tasks
            WHERE id=?
        """
        params = (id,)
        task = db.execute(sql, params).fetchone()

        return render_template("partials/task.jinja", task=task)





#===========================================================
# Configure the app
#===========================================================
load_dotenv()
app.config.from_prefixed_env()
init_logging(app)
init_text_filters(app)
init_date_filters(app)
init_error_handlers(app)
init_database()
register_commands(app)

