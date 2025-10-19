from redash.models.base import db
from redash.models.minimal_data_source import DataSource

mysql_ds = DataSource(
    name="My MySQL DB",
    type="mysql",                  # <-- MySQL type
    host="127.0.0.1",              # your MySQL host
    port=3306,                      # default MySQL port
    dbname="new_data_source",    # your database
    username="root",     # your MySQL username
    password="Ram@2012", # your MySQL password
    options="{}"
)

db.session.add(mysql_ds)
db.session.commit()
print("MySQL DataSource added successfully!")
