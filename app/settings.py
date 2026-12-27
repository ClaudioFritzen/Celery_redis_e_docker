from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


# Classe base compartilhada
class BaseAppSettings(BaseSettings):

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )


# Configurações de e-mail
class SMTPSettings(BaseAppSettings):

    SMTP_HOST: str
    SMTP_PORT: int
    SMTP_FROM: str

    SMTP_USER: str | None = None
    SMTP_PASSWORD: str | None = None


# Configurações de mensageria
class BrokerSettings(BaseAppSettings):

    CELERY_BROKER_URL: str
    CELERY_RESULT_BACKEND: str


# Instância de configuração SMTP
@lru_cache
def get_smtp_settings() -> SMTPSettings:
    return SMTPSettings()


# Instância de configuração Celery
@lru_cache
def get_broker_settings() -> BrokerSettings:
    return BrokerSettings()