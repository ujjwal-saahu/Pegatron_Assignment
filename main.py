from fastapi import FastAPI, HTTPException, UploadFile, File
from pydantic import BaseModel
import pandas as pd
import io

app = FastAPI(title="Pegatron Assignment")

# In-memory database
users = []
user_id_counter = 1  # to track unique user IDs

class User(BaseModel):
    name: str
    age: int

# Root endpoint
@app.get('/')
def index():
    return {"message": "FastAPI! Available endpoints: /create_user, /delete_user/{id}, /get_users, /upload_csv, /average_age"}

@app.post("/create_user/")
def create_user(user: User):
    global user_id_counter
    if not user.name.strip():
        raise HTTPException(status_code=400, detail="Name cannot be empty")
    if user.age == 999:
        raise HTTPException(status_code=400, detail="Age cannot be 999")
    user_dict = user.model_dump()
    user_dict["id"] = user_id_counter
    users.append(user_dict)
    user_id_counter += 1
    return {"message": "User created", "user": user_dict}

@app.delete("/delete_user/{user_id}")
def delete_user(user_id: int):
    global users
    initial_len = len(users)
    users = [u for u in users if u["id"] != user_id]
    if len(users) == initial_len:
        raise HTTPException(status_code=404, detail=f"User with ID {user_id} not found")
    return {"message": f"User with ID {user_id} deleted"}

@app.get("/get_users/")
def get_users():
    return {"users": users}

@app.post("/upload_csv/")
def upload_csv(file: UploadFile = File(...)):
    global user_id_counter
    try:
        df = pd.read_csv(io.StringIO(file.file.read().decode("utf-8")))
        if "name" not in df.columns or "age" not in df.columns:
            raise HTTPException(status_code=400, detail="Missing 'name' or 'age' columns")
        records = df.to_dict(orient="records")
        for record in records:
            record["id"] = user_id_counter
            user_id_counter += 1
            users.append(record)
        return {"message": "CSV users added", "count": len(records)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"CSV processing error: {str(e)}")

@app.get("/average_age/")
def average_age():
    if not users:
        return {"message": "No users available"}
    df = pd.DataFrame(users)
    df["group"] = df["name"].str[0].str.upper()
    result = df.groupby("group")["age"].mean().to_dict()
    return {"average_age_by_first_letter": result}
