from pydantic import BaseModel
from pydantic import BaseModel, Field

class UserCreate(BaseModel):
    username: str
    password: str = Field(..., min_length=4, max_length=72)


class TaskCreate(BaseModel):
    title: str


class TaskOut(BaseModel):
    id: int
    title: str
    completed: bool

    class Config:
        from_attributes = True