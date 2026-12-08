from fastapi import FastAPI, Depends 
from sqlalchemy.orm import Session 
from app import models, schemas 
from app.database import engine, get_db 
models.Base.metadata.create_all(bind=engine) 
app = FastAPI(title='Task Manager API', version='1.0.0') 
@app.get('/health') 
def health(): return {'status': 'ok', 'version': '1.0.0'} 
@app.post('/tasks/', response_model=schemas.TaskResponse) 
def create_task(task: schemas.TaskCreate, db: Session = Depends(get_db)): 
    t = models.Task(title=task.title, description=task.description) 
    db.add(t); db.commit(); db.refresh(t); return t 
@app.get('/tasks/', response_model=list[schemas.TaskResponse]) 
def read_tasks(db: Session = Depends(get_db)): return db.query(models.Task).all()
