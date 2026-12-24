from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):

    app_name: str = "RAG Application"
    model_name: str = "gpt-model"
    api_timeout: int = 30
    environment: str = "development"
    openai_api_key: str

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8"
    )


settings = Settings()

print(settings.model_name)

# Do not print the actual API key.
print("API key loaded:", bool(settings.openai_api_key))