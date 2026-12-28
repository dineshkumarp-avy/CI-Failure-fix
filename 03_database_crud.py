"""
TOPIC 3: Database Integration with SQLAlchemy (full CRUD)
Run:  uvicorn 03_database_crud:app --reload
Creates a local file 'students.db' (SQLite) automatically.

Shows the classic 3-layer setup:
    1. Engine + Session  (connection)
    2. Model             (table definition)
    3. Routes            (Create / Read / Update / Delete)
"""
from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base, Session

# 1. CONNECTION ------------------------------------------------------
# SQLite is a single file. Swap this URL for postgres/mysql later.
engine = create_engine("sqlite:///students.db",
                       connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()


# 2. MODEL = one Python class == one DB table ------------------------
class Student(Base):
    __tablename__ = "students"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    grade = Column(String)


Base.metadata.create_all(bind=engine)   # create the table if missing


# Pydantic schema = shape of incoming/outgoing JSON
class StudentIn(BaseModel):
    name: str
    grade: str


# Dependency that gives each request its own DB session, then closes it
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


app = FastAPI()


# 3. CRUD ROUTES -----------------------------------------------------
@app.post("/students")          # CREATE
def create_student(data: StudentIn, db: Session = Depends(get_db)):
    student = Student(name=data.name, grade=data.grade)
    db.add(student)
    db.commit()
    db.refresh(student)
    return student


@app.get("/students")           # READ all
def read_students(db: Session = Depends(get_db)):
    return db.query(Student).all()


@app.get("/students/{sid}")     # READ one
def read_student(sid: int, db: Session = Depends(get_db)):
    student = db.query(Student).get(sid)
    if not student:
        raise HTTPException(404, "Student not found")
    return student


@app.put("/students/{sid}")     # UPDATE
def update_student(sid: int, data: StudentIn, db: Session = Depends(get_db)):
    student = db.query(Student).get(sid)
    if not student:
        raise HTTPException(404, "Student not found")
    student.name = data.name
    student.grade = data.grade
    db.commit()
    db.refresh(student)   # reload values so the JSON response isn't empty
    return student


@app.delete("/students/{sid}")  # DELETE
def delete_student(sid: int, db: Session = Depends(get_db)):
    student = db.query(Student).get(sid)
    if not student:
        raise HTTPException(404, "Student not found")
    db.delete(student)
    db.commit()
    return {"deleted": sid}
