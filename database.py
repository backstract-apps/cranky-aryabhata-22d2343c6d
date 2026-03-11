

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-984a4c491bf94eba9e4ae1fa135e0b0d-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzMyNDExOTMsInAiOnsicm9hIjp7Im5zIjpbIjAxOWNkZDY5LTM0MDEtNzUxOC04MjA3LTBhMTc2ZGM2MmFmOSJdfSwicnciOnsibnMiOlsiMDE5Y2RkNjktMzQwMS03NTE4LTgyMDctMGExNzZkYzYyYWY5Il19fSwicmlkIjoiMjFhNDgyN2YtZmM3MC00ZjdiLWFjYmYtYTY0MDZiYzE4MDFlIn0.O13Sdb8uCjpocIqwKI3tF_eaKtfdrQJ5epO271zYfSUkbVHsSoWk211164xb8EBa3AW8P1JlPs-Az5N53W6fAQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

