from dataclasses import dataclass
import os


@dataclass(frozen=True)
class Settings:
    DATABASE_URL: str
    cors: list[str]


def get_settings():
    return Settings(
        DATABASE_URL=os.getenv("DATABASE_URL"),
        cors=["*"]
    )
