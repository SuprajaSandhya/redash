# minimal_data_source.py

from redash.models.base import db
from sqlalchemy import Column, Integer, String, Text

class DataSource(db.Model):
    __tablename__ = "data_sources"

    id = Column(Integer, primary_key=True)
    name = Column(String(255), nullable=False)
    type = Column(String(50), nullable=False)
    host = Column(String(255))
    port = Column(Integer)
    dbname = Column(String(255))
    username = Column(String(255))
    password = Column(String(255))
    options = Column(Text)
