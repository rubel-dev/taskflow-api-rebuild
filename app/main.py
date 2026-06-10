from fastapi import FastAPI
from app.models.task import Task
from app.database import Base, engine

app = FastAPI()
Base.metadata.create_all(bind = engine)
@app.get('/')
def home():
    return {"message":"I am working well"}