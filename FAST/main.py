from typing import List
from uuid import UUID, uuid4

from fastapi import FastAPI, HTTPException

from models import User,Gender,Role, UserUpdateRequest

app=FastAPI()

db: List[User]=[
    User(
        id=UUID("068297b7-513c-4b02-a53f-317b5fe1a319"),
        f_name="Laila",
        l_name="Jaan",
        gender=Gender.female,

        roles=[Role.student]
        ),
    User(
        id=UUID("4073e890-ca98-4a3f-a007-e354234906d7"),
        f_name="Alex",
        l_name="Jones",
        gender=Gender.male,

        roles=[Role.admin,Role.user]
        )
                
            ]
@app.get("/")
def root():
    return {"Hello":"yos"} 

@app.get("/api/v1/users")
async def fetch_users():
    return db

@app.post("/api/v1/users")
async def register_user(user:User):
    db.append(user)
    return {"id":user.id}

@app.delete("/api/v1/users/{user_id}")
async def delete_user(user_id:UUID):
    for user in db:
        if user.id==user_id:
            db.remove(user)
            return
    raise HTTPException(
        status_code=404,
        detail=f"user with id: {user_id} does not exist"
    )


@app.put("/api/v1/users/{user_id}")
async def update_user(user_update:UserUpdateRequest,user_id:UUID):
    for user in db:
        if user.id==user_id:
            if user_update.f_name is not None:
                user.f_name=user_update.f_name
            if user_update.l_name is not None:
                user.l_name=user_update.l_name
            if user_update.middle_name is not None:
                user.middle_name=user_update.middle_name
            if user_update.roles is not None:
                user.roles=user_update.roles
            return
        raise HTTPException(
            status_code=404,
            detail=f"user with id: {user_id} does not exist"
        )