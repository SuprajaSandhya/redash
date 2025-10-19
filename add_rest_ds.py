from redash import create_app
from redash.models import db
from redash.models.data_sources import DataSource

app = create_app()

with app.app_context():
    ds = DataSource(
        name="My REST API",
        type="rest_ds",  # must match your custom query runner's name
        options={"base_url": "https://jsonplaceholder.typicode.com"}
    )
    db.session.add(ds)
    db.session.commit()
    print("REST DataSource added successfully.")
