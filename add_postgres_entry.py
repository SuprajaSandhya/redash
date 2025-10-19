#add_postgres_entry.py
from redash.models.minimal_data_source import DataSource, db
from redash import settings
from flask import Flask

# Create a minimal Flask app context
app = Flask(__name__)
app.config.from_object(settings)

# Needed to access db outside normal Redash app
with app.app_context():
    # Create a new Postgres DataSource entry
    postgres_ds = DataSource(
        name="My Postgres DB",
        type="postgres",
        host="127.0.0.1",
        port=5432,
        dbname="my_postgres_database",
        username="postgres_user",
        password="postgres_password",
        options=None
    )

    db.session.add(postgres_ds)
    db.session.commit()
    print("Postgres DataSource added successfully!")
