from fastapi import FastAPI, HTTPException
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

app = FastAPI()

users = [
    {"id": 1, "name": "Alice", "age": 25, "role": "user"},
    {"id": 2, "name": "Bob", "age": 31, "role": "user"},
    {"id": 3, "name": "Charlie", "age": 19, "role": "user"},
    {"id": 4, "name": "Diana", "age": 42, "role": "moderator"}
]

# Update a user by ID
@app.put("/users/{user_id}", status_code=200)
def update_user(user_id: int, user_update: UserUpdate):
    user = next((user for user in users if user["id"] == user_id), None)
    if user is not None:
        user.update(user_update.model_dump())
        return user

    raise HTTPException(
        status_code=404, detail="User not found"
        )

# Create a new user
@app.post("/users", status_code=201)
def create_user(user: UserCreate):
    new_id = max(existing_user["id"] for existing_user in users) + 1 if users else 1
    new_user = {"id": new_id, **user.model_dump()}
    users.append(new_user)
    return new_user

# Show home page
@app.get("/")
def home():
    return {"message": "Hello, world!"}


# Show all users
@app.get("/users")
def get_users():
    return users


# Get a specific user by ID
@app.get("/users/{user_id}")
def get_user(user_id: int):
    user = next((user for user in users if user["id"] == user_id), None)
    if user is not None:
        return user

    raise HTTPException(
        status_code=404, detail="User not found"
        )

# Patch a user by ID
@app.patch("/users/{user_id}", status_code=200)
def patch_user(user_id: int, user_patch: UserPatch):
    user = next((user for user in users if user["id"] == user_id), None)
    if user is not None:
        update_data = user_patch.model_dump(exclude_unset=True)
        if not update_data:
            raise HTTPException(
                status_code=400, detail="No fields provided for update"
            )
        update_data = user_patch.model_dump(exclude_unset=True)
        user.update(update_data)
        return user

    raise HTTPException(
        status_code=404, detail="User not found"
        )

# Delete a user by ID
@app.delete("/users/{user_id}", status_code=200)
def delete_user(user_id: int):
    user = next((user for user in users if user["id"] == user_id), None)
    if user is not None:
        users.remove(user)
        return {"message": f"User with ID {user_id} deleted successfully."}
    raise HTTPException(
        status_code=404, detail="User not found"
        )