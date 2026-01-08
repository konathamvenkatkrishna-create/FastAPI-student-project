from fastapi import FastAPI
from database import engine
import db_model
from routes.CRUD_op import router as crud_router
app = FastAPI()
db_model.Base.metadata.create_all(bind=engine)
app.include_router(crud_router)
@app.get("/")
def index():
    return {"Welcome to Student Management System "}