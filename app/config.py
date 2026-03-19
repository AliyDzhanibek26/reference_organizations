from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql://secunda:secunda_password@localhost:5432/secunda"
    API_KEY: str = "super-secret-api-key"

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8"}


settings = Settings()
