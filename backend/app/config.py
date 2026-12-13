from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    app_name: str = "Presentation Generation API"
    app_version: str = "1.0.0"
    debug: bool = False

    max_file_size_bytes: int = 100 * 1024 * 1024
    max_source_files: int = 10
    max_source_pages: int = 150

    storage_base_path: str = "./artifacts"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        extra = "ignore"


settings = Settings()
