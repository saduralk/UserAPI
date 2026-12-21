from pydantic import BaseModel

class UserCreate(BaseModel):
    name: str
    age: int
    role: str

class UserUpdate(BaseModel):
    name: str
    age: int
    role: str

class UserPatch(BaseModel):
    name: str | None = None
    age: int | None = None
    role: str | None = None