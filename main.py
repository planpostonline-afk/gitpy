from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

users = [ {"id": 1, "name": "Ian"},
    {"id": 2, "name": "Dean"}]
next_id = 3
class UserCreate(BaseModel):
    name: str
    email: str

@app.get("/")
def root():
    return {"message": "Привет, это мой первый API!"}

@app.get("/users")
def get_users():
    return users

@app.get("/users/{user_id}")
def get_user(user_id:int):
    for user in users:
        if user ["id"] == user_id:
            return user
    raise HTTPException(status_code=404, detail="User not found")

@app.post("/users", status_code=201)
def create_user(user: UserCreate):
    global next_id
    new_user = {
        "id": next_id,
        "name": user.name,
        "email": user.email
    }
    users.append(new_user)
    next_id += 1
    return new_user

@app.put("/users/{user_id}")
def update_user(user_id:int, user:UserCreate):
    for u in users:
        if u["id"] == user_id:
            u["name"] = user.name
            u["email"] = user.email
            return u
    raise HTTPException(status_code=404, detail="User not found")

@app.delete("/users/{user_id}", status_code=204)
def delete_user(user_id: int):
    for i, u in enumerate(users):
        if u["id"] == user_id:
            users.pop(i)
            return
    raise HTTPException(status_code=404, detail="User not found")

    # Это тестовое изменение для проверки git