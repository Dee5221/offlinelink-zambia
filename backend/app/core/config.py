from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_env: str = "development"
    app_name: str = "OfflineLink Zambia API"
    api_v1_prefix: str = "/api/v1"
    database_url: str = (
        "postgresql+psycopg://offlinelink:replace_with_a_local_password"
        "@localhost:5432/offlinelink_dev"
    )

    model_config = SettingsConfigDict(
        env_file="../.env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()
