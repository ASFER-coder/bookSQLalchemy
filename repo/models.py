from sqlalchemy import Table, Column, Integer, String, Float
from repo.db import metadata, engine


books = Table(
    "books",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("title", String, nullable=False),
    Column("author", String, nullable=False),
    Column("year", Integer, nullable=False),
    Column("price", Float, nullable=False),
)

metadata.create_all(engine)
