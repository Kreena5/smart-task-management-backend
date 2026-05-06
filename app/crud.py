from datetime import datetime, timezone
from sqlalchemy.orm import Session
from sqlalchemy import func
from app import models, schemas


def create_user(db: Session, user: schemas.UserCreate):
    db_user = models.User(**user.model_dump())
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def get_users(db: Session):
    return db.query(models.User).order_by(models.User.created_at.desc()).all()


def get_user(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()


def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()


def create_task(db: Session, task: schemas.TaskCreate):
    db_task = models.Task(**task.model_dump())
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task


def get_tasks(
    db: Session,
    status=None,
    priority=None,
    assigned_user_id=None,
):
    query = db.query(models.Task)

    if status:
        query = query.filter(models.Task.status == status)
    if priority:
        query = query.filter(models.Task.priority == priority)
    if assigned_user_id:
        query = query.filter(models.Task.assigned_user_id == assigned_user_id)

    return query.order_by(models.Task.deadline.asc(), models.Task.priority.desc()).all()


def get_task(db: Session, task_id: int):
    return db.query(models.Task).filter(models.Task.id == task_id).first()


def update_task(db: Session, task_id: int, task_update: schemas.TaskUpdate):
    db_task = get_task(db, task_id)

    if not db_task:
        return None

    update_data = task_update.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(db_task, field, value)

    db.commit()
    db.refresh(db_task)
    return db_task


def delete_task(db: Session, task_id: int):
    db_task = get_task(db, task_id)

    if not db_task:
        return None

    db.delete(db_task)
    db.commit()
    return db_task


def get_task_summary(db: Session):
    now = datetime.now(timezone.utc)

    total_tasks = db.query(models.Task).count()
    todo = db.query(models.Task).filter(models.Task.status == models.TaskStatus.TODO).count()
    in_progress = db.query(models.Task).filter(models.Task.status == models.TaskStatus.IN_PROGRESS).count()
    completed = db.query(models.Task).filter(models.Task.status == models.TaskStatus.COMPLETED).count()
    blocked = db.query(models.Task).filter(models.Task.status == models.TaskStatus.BLOCKED).count()
    high_priority = db.query(models.Task).filter(models.Task.priority.in_([
        models.TaskPriority.HIGH,
        models.TaskPriority.URGENT
    ])).count()
    overdue = db.query(models.Task).filter(
        models.Task.deadline < now,
        models.Task.status != models.TaskStatus.COMPLETED
    ).count()

    return {
        "total_tasks": total_tasks,
        "todo": todo,
        "in_progress": in_progress,
        "completed": completed,
        "blocked": blocked,
        "high_priority": high_priority,
        "overdue": overdue,
    }
