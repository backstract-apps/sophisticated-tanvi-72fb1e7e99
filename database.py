

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-4b35d20aec5248fe94e0c9eebbffcd16-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Njg4MDg3NDYsInAiOnsicm9hIjp7Im5zIjpbImFmNjUzY2JlLTZhYjMtNGQ1Yi1hM2I5LTJkMTVjYzNkY2IyZSJdfSwicnciOnsibnMiOlsiYWY2NTNjYmUtNmFiMy00ZDViLWEzYjktMmQxNWNjM2RjYjJlIl19fSwicmlkIjoiOTJlMThiZjQtMzY4NS00MDM4LTlmODgtNmZiMmIwMjNkODM4In0.tj3wusJTgmvU9XrL8DUVheQWSjYRNdZch4i3mlPvgac-g34r4CyHUERxv3NpFBCsnX_hlbs8Y83JEL71Q1pGCg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

