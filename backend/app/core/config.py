from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    APP_NAME: str = "JustyChat API"
    APP_VERSION: str = "1.0.0"

    DATABASE_URL: str

    DEBUG: bool = True

    SECRET_KEY: str

    ALGORITHM: str = "HS256"

    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    BACKEND_CORS_ORIGINS: str = ""

    UPLOAD_DIR: str = "uploads"

    MAX_FILE_SIZE: int = 10485760


    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


settings = Settings()