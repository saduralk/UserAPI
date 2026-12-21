from fastapi import APIRouter, HTTPException
from schemas import UserCreate, UserUpdate, UserPatch
from data import users

router = APIRouter()

@router.get("/users")
def get_users():
    return users

# Update a user by ID
@router.put("/users/{user_id}", status_code=200)
def update_user(user_id: int, user_update: UserUpdate):
    user = next((user for user in users if user["id"] == user_id), None)
    if user is not None:
        user.update(user_update.model_dump())
        return user

    raise HTTPException(
        status_code=404, detail="User not found"
        )

# Get a specific user by ID
@router.get("/users/{user_id}")
def get_user(user_id: int):
    user = next((user for user in users if user["id"] == user_id), None)
    if user is not None:
        return user

    raise HTTPException(
        status_code=404, detail="User not found"
        )

# Patch a user by ID
@router.patch("/users/{user_id}", status_code=200)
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
@router.delete("/users/{user_id}", status_code=200)
def delete_user(user_id: int):
    user = next((user for user in users if user["id"] == user_id), None)
    if user is not None:
        users.remove(user)
        return {"message": f"User with ID {user_id} deleted successfully."}
    raise HTTPException(
        status_code=404, detail="User not found"
        )

# Create a new user
@router.post("/users", status_code=201)
def create_user(user: UserCreate):
    new_id = max(existing_user["id"] for existing_user in users) + 1 if users else 1
    new_user = {"id": new_id, **user.model_dump()}
    users.append(new_user)
    return new_user