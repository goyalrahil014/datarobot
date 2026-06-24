from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name: str = "Data Analyst Agent"
    openai_api_key: str = ""
    model: str = "gpt-4o"
    max_tokens: int = 4096

    class Config:
        env_file = ".env"

settings = Settings()
