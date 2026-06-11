from fastapi import FastAPI
from app.models.task import Task
from app.database import Base, engine
from app.routers.task import router as task_router
from app.routers.user import router as user_router

import utils.transport
import utils.session
app = FastAPI()
app.include_router(task_router)
app.include_router(user_router)

Base.metadata.create_all(bind = engine)

@app.get('/')
def home():
    return {"message":"I am working well"}