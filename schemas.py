from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Departments(BaseModel):
    name: str
    location: Optional[str]=None


class ReadDepartments(BaseModel):
    name: str
    location: Optional[str]=None
    class Config:
        from_attributes = True


class Employees(BaseModel):
    name: str
    email: Optional[str]=None
    hire_date: Optional[datetime.date]=None
    dept_id: Optional[int]=None


class ReadEmployees(BaseModel):
    name: str
    email: Optional[str]=None
    hire_date: Optional[datetime.date]=None
    dept_id: Optional[int]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    first_name: Optional[str]=None
    last_name: Optional[str]=None


class ReadUsers(BaseModel):
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    first_name: Optional[str]=None
    last_name: Optional[str]=None

    class Config:
        from_attributes = True



class PostDepartments(BaseModel):
    name: Optional[str]=None
    location: Optional[str]=None

    class Config:
        from_attributes = True



class PutDepartmentsDeptId(BaseModel):
    dept_id: Optional[int]=None
    name: Optional[str]=None
    location: Optional[str]=None

    class Config:
        from_attributes = True



class PutEmployeesEmpId(BaseModel):
    emp_id: Optional[int]=None
    name: Optional[str]=None
    email: Optional[str]=None
    hire_date: Optional[Any]=None
    dept_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostEmployees(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    hire_date: Optional[Any]=None
    dept_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None

    class Config:
        from_attributes = True

