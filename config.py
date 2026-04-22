from urllib.parse import quote_plus
from pydantic import SecretStr, Field, computed_field

from pydantic_settings import BaseSettings, SettingsConfigDict



class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    SECRET_KEY: SecretStr
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    # S3 Configuration
    S3_BUCKET_NAME: str
    S3_REGION: str = "us-east-1"
    S3_ACCESS_KEY_ID: SecretStr | None = None
    S3_SECRET_ACCESS_KEY: SecretStr | None = None
    S3_ENDPOINT_URL: str | None = None

    MAX_UPLOAD_SIZE_BYTES: int = 5 * 1024 * 1024  # 5 MB
    POST_PER_PAGE: int = 10
    RESET_TOKEN_EXPIRE_MINUTES: int = 60 # 1 hour
    MAIL_SERVER: str = "localhost"
    MAIL_PORT: int = 587
    MAIL_USERNAME: str = ""
    MAIL_PASSWORD: SecretStr = SecretStr("")
    MAIL_FROM: str = "noreply@example.com"
    MAIL_USE_TLS: bool = True
    POSTGRES_HOST: str = "localhost"
    POSTGRES_USER: str = "bloguser"
    POSTGRES_PASSWORD: SecretStr
    POSTGRES_PORT: int = 5432
    POSTGRES_DB: str = "blogdb"


    FRONTEND_URL: str = "http://localhost:8000"

    @computed_field
    @property
    def DATABASE_URL(self) -> str:
        password = quote_plus(self.POSTGRES_PASSWORD.get_secret_value())
        return f"postgresql+psycopg://{self.POSTGRES_USER}:{password}@{self.POSTGRES_HOST}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"

settings = Settings()