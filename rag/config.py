from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file="../.env",
        extra="ignore",
        hide_input_in_errors=True,
    )
    postgres_host: str = "localhost"
    postgres_port: int = 5432
    postgres_db: str = "flowworks"
    postgres_user: str = "flowworks"
    postgres_password: SecretStr
    openai_api_key: SecretStr
    embedding_model: str = "text-embedding-3-small"
    embedding_dim: int = 1536


settings = Settings()