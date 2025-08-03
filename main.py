from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from models import init_db, create_user, validate_user

app = FastAPI()
init_db()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/register")
def register(user: dict):
    success = create_user(user["name"], user["email"], user["password"])
    if not success:
        raise HTTPException(status_code=400, detail="User already exists")
    return {"message": "User registered successfully"}

@app.post("/login")
def login(user: dict):
    if validate_user(user["email"], user["password"]):
        return {"message": "Login successful"}
    raise HTTPException(status_code=401, detail="Invalid credentials")
