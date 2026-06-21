from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class Student(BaseModel):
    name:str = "Rohit Kumar" #setting a default value
    roll_no:int
    age:Optional[int] =None #making the field optional
    mail:EmailStr = 'example@env.in'#using a specific type for email validation
    cgpa: float = Field(..., gt=0.0, lt=10.0) #using Field to set constraints on the cgpa field

student={ 'roll_no': '120', 'cgpa':1} # here  we are giving the roll_no as a string instead of an integer, but pydantic will automatically convert it to the correct type based on the model definition. This is one of the key features of pydantic, which allows for data validation and type coercion.
student_obj=Student(**student)
print(student_obj)