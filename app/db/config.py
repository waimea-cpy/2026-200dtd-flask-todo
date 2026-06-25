#============================================================================
# Database schema and seed data configuration
#============================================================================


#----------------------------------------------------------------------------
# Table definitions
#----------------------------------------------------------------------------
# Define your tables with a name, a schema and optional seed/sample data,
# using this format, and then add the tables to the Table Registry below:
#
# class TableName:
#     NAME      = "name"
#     SCHEMA    = "CREATE TABLE name (...)"
#     SEED_DATA = "INSERT INTO name (...)" or None
#----------------------------------------------------------------------------

class TasksTable:

    NAME = "tasks"

    SCHEMA = """
        CREATE TABLE tasks (
            id       INTEGER PRIMARY KEY AUTOINCREMENT,
            name     TEXT NOT NULL,
            priority INTEGER DEFAULT 3,
            complete INTEGER DEFAULT 0
        )
    """

    SEED_DATA = """
        INSERT INTO tasks (name, priority, complete)
        VALUES
            ("Feed the cat",         4, 1),
            ("Kick a dog",           5, 0),
            ("Destroy all leopards", 1, 0),
            ("Fight a badger",       2, 0),
            ("Eat five lemons",      4, 0),
            ("Get a kidney",         5, 1),
            ("Find out about Dave",  5, 0),
            ("Tell her the secret",  3, 1)
    """

# Add more table classes here...



#----------------------------------------------------------------------------
# Table registry
#----------------------------------------------------------------------------
# Register all of your tables by adding them to the TABLES list here:
#
# TABLES = [
#     Table1,
#     Table2,
#     etc.
# ]
#
# Note: The table order is important - Create the tables that have
#       foreign keys AFTER the tables they link to have been created
#----------------------------------------------------------------------------

TABLES = [
    TasksTable,
    # Add more tables here...
]

