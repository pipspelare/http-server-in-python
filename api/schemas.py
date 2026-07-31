from pydantic import BaseModel


class UserPublicSchema(BaseModel):
    email: str
    name: str


class UserPrivateSchema(BaseModel):
    id: str
    email: str
    name: str


class UserLoginSchema(BaseModel):
    email: str
    password: str


class UserCreateSchema(BaseModel):
    name: str
    email: str
    password: str


class UserUpdateNameSchema(BaseModel):
    id: str
    email: str
