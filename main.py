from fastapi import FastAPI, HTTPException
from schemas import UserCreate, UserUpdate, UserPatch
from routers import users as users_router
from data import users

app = FastAPI()
app.include_router(users_router.router)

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