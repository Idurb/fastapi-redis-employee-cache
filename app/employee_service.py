import json
from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models import Employee
from app.schemas import EmployeeCreate, EmployeeUpdate
from app.redis_client import redis_client
from app.config import CACHE_EXPIRE_SECONDS


def employee_cache_key(employee_id: int):
    return f"employee:{employee_id}"


def create_employee(db: Session, employee: EmployeeCreate):
    existing_employee = db.query(Employee).filter(
        Employee.email == employee.email
    ).first()

    if existing_employee:
        raise HTTPException(
            status_code=400,
            detail="Employee email already exists"
        )

    new_employee = Employee(
        name=employee.name,
        email=employee.email,
        department=employee.department,
        salary=employee.salary
    )

    db.add(new_employee)
    db.commit()
    db.refresh(new_employee)

    return new_employee


def get_all_employees(db: Session):
    return db.query(Employee).all()


def get_employee_by_id(db: Session, employee_id: int):
    cache_key = employee_cache_key(employee_id)

    cached_employee = redis_client.get(cache_key)

    if cached_employee:
        return {
            "source": "redis_cache",
            "data": json.loads(cached_employee)
        }

    employee = db.query(Employee).filter(
        Employee.id == employee_id
    ).first()

    if not employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    employee_data = {
        "id": employee.id,
        "name": employee.name,
        "email": employee.email,
        "department": employee.department,
        "salary": employee.salary
    }

    redis_client.setex(
        cache_key,
        CACHE_EXPIRE_SECONDS,
        json.dumps(employee_data)
    )

    return {
        "source": "database",
        "data": employee_data
    }


def update_employee(db: Session, employee_id: int, employee_update: EmployeeUpdate):
    employee = db.query(Employee).filter(
        Employee.id == employee_id
    ).first()

    if not employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    employee.name = employee_update.name
    employee.email = employee_update.email
    employee.department = employee_update.department
    employee.salary = employee_update.salary

    db.commit()
    db.refresh(employee)

    redis_client.delete(employee_cache_key(employee_id))

    return employee


def delete_employee(db: Session, employee_id: int):
    employee = db.query(Employee).filter(
        Employee.id == employee_id
    ).first()

    if not employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    db.delete(employee)
    db.commit()

    redis_client.delete(employee_cache_key(employee_id))

    return {
        "message": "Employee deleted successfully"
    }