from sqlalchemy import text
from src.db.database import engine

with engine.connect() as connection:
    result = connection.execute(text("SELECT VERSION()"))
    print("Connected to MySQL!")
    print("MySQL version:", result.scalar())