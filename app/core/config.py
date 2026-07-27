import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    DATABASE_URL: str
    cors_allowed_origin: list[str]


def get_settings() -> Settings:
    database_url = os.getenv(
        "DATABASE_URL",
        "postgresql+psycopg://postgres:admin@localhost:15432/postgres"
    )

    cors_origins = os.getenv("CORS_ORIGINS", "http://localhost:3000").split(",")

    return Settings(
        DATABASE_URL=database_url,
        cors_allowed_origin=cors_origins
    )


# def get_settings() -> Settings:
#     return Settings(
#         DATABASE_URL="postgresql+psycopg://postgres:admin@127.0.0.1:15432/postgres",
#         cors_allowed_origin=["http://localhost:3000"]
#     )
