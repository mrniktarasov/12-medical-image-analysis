from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # App
    app_port: int
    secret_key: str
    access_token_expire_minutes: int
    jwt_algorithm: str = "HS256"
    model_name: str = "ResNet-50"

    # Postgres
    postgres_user: str
    postgres_password: str
    postgres_db: str
    postgres_port: int
    database_url: str


settings = Settings()
