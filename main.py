from fastapi import FastAPI
from routers import users as users_router

app = FastAPI()
app.include_router(users_router.router)

# Show home page
@app.get("/")
def home():
    return {"message": "Hello, world!"}