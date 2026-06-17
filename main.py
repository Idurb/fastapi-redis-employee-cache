from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from app.database import Base, engine, get_db
from app.schemas import EmployeeCreate, EmployeeUpdate, EmployeeResponse
from app.employee_service import (
    create_employee,
    get_all_employees,
    get_employee_by_id,
    update_employee,
    delete_employee
)

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="FastAPI Redis Employee Cache API",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Employee Cache API is running"
    }


@app.post("/employees", response_model=EmployeeResponse)
def add_employee(
    employee: EmployeeCreate,
    db: Session = Depends(get_db)
):
    return create_employee(db, employee)


@app.get("/employees")
def list_employees(db: Session = Depends(get_db)):
    return get_all_employees(db)


@app.get("/employees/{employee_id}")
def get_employee(
    employee_id: int,
    db: Session = Depends(get_db)
):
    return get_employee_by_id(db, employee_id)


@app.put("/employees/{employee_id}", response_model=EmployeeResponse)
def edit_employee(
    employee_id: int,
    employee: EmployeeUpdate,
    db: Session = Depends(get_db)
):
    return update_employee(db, employee_id, employee)


@app.delete("/employees/{employee_id}")
def remove_employee(
    employee_id: int,
    db: Session = Depends(get_db)
):
    return delete_employee(db, employee_id)