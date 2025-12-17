from fastapi import FastAPI
from database import engine, Base
from routers import student, group


Base.metadata.create_all(engine)


app = FastAPI()


app.include_router(student.router)
app.include_router(group.router)