from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from app import models, schemas
from app.database import engine, get_db
models.Base.metadata.create_all(bind=engine)
app = FastAPI(title="Task Manager API", version="1.1.0")
@app.get("/health")
def health(): return {"status": "ok", "version": "1.1.0"}
@app.post("/tasks/", response_model=schemas.TaskResponse)
def create_task(task: schemas.TaskCreate, db: Session = Depends(get_db)):
    t = models.Task(title=task.title, description=task.description, priority=task.priority)
    db.add(t); db.commit(); db.refresh(t); return t
@app.get("/tasks/", response_model=list[schemas.TaskResponse])
def read_tasks(db: Session = Depends(get_db)): return db.query(models.Task).all()
@app.patch("/tasks/{task_id}/complete", response_model=schemas.TaskResponse)
def complete_task(task_id: int, db: Session = Depends(get_db)):
    t = db.query(models.Task).filter(models.Task.id == task_id).first()
    t.completed = True; db.commit(); db.refresh(t); return t
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db)):
    t = db.query(models.Task).filter(models.Task.id == task_id).first()
    db.delete(t); db.commit(); return {"deleted": task_id}
@app.get("/stats")
def get_stats(db: Session = Depends(get_db)):
    tasks = db.query(models.Task).all()
    done = sum(1 for t in tasks if t.completed)
    return {"total": len(tasks), "completed": done, "pending": len(tasks) - done}
