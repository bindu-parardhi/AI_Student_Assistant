from pydantic import BaseModel

#api json request validation
class Student(BaseModel):
    id: int
    name: str
    age: int
    city: str

    class Config:
        from_attributes = True