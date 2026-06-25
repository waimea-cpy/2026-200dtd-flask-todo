#===========================================================
# APP NAME HERE
# By YOUR NAME HERE
#===========================================================

from flask import Flask, request, session, render_template, flash, redirect, send_file, make_response
from werkzeug.security import generate_password_hash, check_password_hash
from dotenv import load_dotenv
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
            ORDER BY priority DESC
        """
        params = ()
        tasks_to_do = db.execute(sql, params).fetchall()

        sql = """
            SELECT id, name, priority, complete
            FROM tasks
            WHERE complete=1
            ORDER BY priority DESC
        """
        params = ()
        tasks_done = db.execute(sql, params).fetchall()

        return render_template(
            "pages/task_list.jinja",
            tasks_to_do=tasks_to_do,
            tasks_done=tasks_done
        )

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

