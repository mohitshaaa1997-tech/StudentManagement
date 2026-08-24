from enum import Enum
from pydantic import BaseModel, Field
from typing import Literal,List


#Payload Schemas
class Courses(str, Enum):
    PYTHON = "Python"
    HTML = "HTML"
    CSS = "CSS"
    SQL = "SQL"
    POWERBI = "POWERBI"



class NewStudent(BaseModel):
    Name    :   str
    Age     :   int = Field(ge=8)
    Gender  :   Literal["M","F"]
    MobileNo:   str = Field(min_length=10,max_length=10,pattern=r"^\d{10}$")
    Courses :   List[Courses]


#Response Schema
class ViewStudents(BaseModel):
    Student_Id  :   int
    Name    :   str
    Courses :   List[Courses]