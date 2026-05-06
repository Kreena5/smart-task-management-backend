from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app import crud, schemas, models
from app.utils.logger import logger

router = APIRouter(prefix="/tasks", tags=["Tasks"])


@router.post("", response_model=schemas.TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(task: schemas.TaskCreate, db: Session = Depends(get_db)):
    if task.assigned_user_id:
        user = crud.get_user(db, task.assigned_user_id)
        if not user:
            raise HTTPException(status_code=404, detail="Assigned user not found")

    created_task = crud.create_task(db, task)
    logger.info(f"Created task with id={created_task.id}")
    return created_task


@router.get("", response_model=list[schemas.TaskResponse])
def get_tasks(
    status: models.TaskStatus | None = None,
    priority: models.TaskPriority | None = None,
    assigned_user_id: int | None = None,
    db: Session = Depends(get_db),
):
    return crud.get_tasks(db, status, priority, assigned_user_id)


@router.get("/reports/summary", response_model=schemas.TaskSummaryResponse)
def get_task_summary(db: Session = Depends(get_db)):
    return crud.get_task_summary(db)


@router.get("/{task_id}", response_model=schemas.TaskResponse)
def get_task(task_id: int, db: Session = Depends(get_db)):
    task = crud.get_task(db, task_id)

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    return task


@router.put("/{task_id}", response_model=schemas.TaskResponse)
def update_task(task_id: int, task_update: schemas.TaskUpdate, db: Session = Depends(get_db)):
    if task_update.assigned_user_id:
        user = crud.get_user(db, task_update.assigned_user_id)
        if not user:
            raise HTTPException(status_code=404, detail="Assigned user not found")

    updated_task = crud.update_task(db, task_id, task_update)

    if not updated_task:
        raise HTTPException(status_code=404, detail="Task not found")

    logger.info(f"Updated task with id={task_id}")
    return updated_task


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int, db: Session = Depends(get_db)):
    deleted_task = crud.delete_task(db, task_id)

    if not deleted_task:
        raise HTTPException(status_code=404, detail="Task not found")

    logger.info(f"Deleted task with id={task_id}")
    return None
