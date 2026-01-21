

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-5ba72e97f5ca450095ace5d546a57f48-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Njg5OTQ4ODksInAiOnsicm9hIjp7Im5zIjpbIjMzYTRjM2YwLTc4MzctNDM4OS05NDU5LThjYWQ1ZjdiYmM3ZiJdfSwicnciOnsibnMiOlsiMzNhNGMzZjAtNzgzNy00Mzg5LTk0NTktOGNhZDVmN2JiYzdmIl19fSwicmlkIjoiOGYzOGRhNjktOTBjOS00YWI5LWFlMzEtYjU2MTMyZjkxZGJjIn0.8fs1yLBboiWyKHTJijHi6dNsEe6bXaWE9FX_GPVVxx_BlPLeeXyD3Ik7gcLXF5AizqmkyLsr8mx6dfy5anQ7Bw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

