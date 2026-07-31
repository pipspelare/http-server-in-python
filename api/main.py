import logging
from fastapi import FastAPI, Request, Depends, Response
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from schemas import (UserPublicSchema,
                     UserPrivateSchema,
                     UserCreateSchema,
                     UserUpdateNameSchema,
                     UserLoginSchema)
from sqlalchemy.orm import Session
from sqlalchemy import select, exc
from config import get_settings
from uuid import uuid4
from db import Base, get_db, engine, UserORM


settings = get_settings()


@asynccontextmanager
async def lifespan(_: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(lifespan=lifespan)

logger = logging.getLogger("uvicorn.error")
logger.setLevel(logging.DEBUG)

if not logger.handlers:
    handler = logging.StreamHandler()
    handler.setLevel(logging.DEBUG)
    logger.addHandler(handler)


@app.middleware("http")
async def log_requests_with_body(request: Request, call_next):
    body = await request.body()
    logger.debug(
        "Request: %s %s | Body: %s",
        request.method,
        request.url.path,
        body.decode("utf-8", errors="replace"),
    )

    async def receive():
        return {"type": "http.request", "body": body}

    request._receive = receive

    response = await call_next(request)
    return response

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS", "HEAD"],
)


def userORM_to_public(user_orm):
    return UserPublicSchema(name=user_orm.name, email=user_orm.email)


def userORM_to_private(user_orm):
    return UserPrivateSchema(id=user_orm.id, name=user_orm.name, email=user_orm.email)


@app.get("/api/get_users")
def get_users(db: Session = Depends(get_db)) -> list[UserPublicSchema]:

    users_orm = db.scalars(select(UserORM)).all()
    return [userORM_to_public(user) for user in users_orm]


@app.get("/api/admin/users")
def users(db: Session = Depends(get_db)) -> list[UserPrivateSchema]:

    users_orm = db.scalars(select(UserORM)).all()
    return [userORM_to_private(user) for user in users_orm]


@app.post("/api/create_user", status_code=201)
def create_user(response: Response, payload: UserCreateSchema, db: Session = Depends(get_db), ):

    new_user = UserORM(id=str(uuid4()), name=payload.name,
                       email=payload.email, password=payload.password)
    try:
        db.add(new_user)
        db.commit()

    except exc.IntegrityError:
        response.status_code = 409
        return {"message": "User already exists"}

    return {"message": "User created"}


@app.post("/api/login")
def login(payload: UserLoginSchema, db: Session = Depends(get_db)):

    user = db.get(UserORM, payload.email)
    if user:
        if user.password == payload.password:
            return {"message": "logged in"}
        else:
            return {"message": "incorrect user or password"}
    else:
        return {"message": "incorrect user or password"}


@app.patch("/api/change_username/{username}")
def change_username(username,
                    payload: UserUpdateNameSchema,
                    db: Session = Depends(get_db)):

    users_orm = db.scalars(select(UserORM)).all()

    for user in users_orm:
        if user.id == payload.id:
            user.name = username
            db.commit()
            return {"message": f"username changed to {user.name}"}
    else:
        return {"message": "no such user"}


@app.delete("/api/delete_user/{user_id}/", status_code=204)
def delete_user(user_id, db: Session = Depends(get_db)):

    users_orm = db.scalars(select(UserORM)).all()
    for user in users_orm:
        if user.id == user_id:
            db.delete(user)
            db.commit()
