from fastapi import FastAPI
from app.database import Base, engine
from app.routers import users, tasks
from app.utils.logger import logger

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Smart Task Management Backend System",
    description="REST API backend for managing users, tasks, priorities, assignments, and deadlines.",
    version="1.0.0",
)

app.include_router(users.router)
app.include_router(tasks.router)


@app.get("/")
def root():
    logger.info("Health check endpoint called")
    return {
        "message": "Smart Task Management Backend System is running",
        "docs": "/docs"
    }
