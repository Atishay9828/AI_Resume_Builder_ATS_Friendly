import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    GEMINI_API_KEY: str = ""
    DATA_DIR: str = "data"
    PROMPTS_DIR: str = "prompts"
    OUTPUT_DIR: str = "outputs"
    
    class Config:
        env_file = ".env"

settings = Settings()

# Support case where user placed the name of their system variable in .env
raw_key = settings.GEMINI_API_KEY.strip(' "\'')
if raw_key and os.getenv(raw_key):
    settings.GEMINI_API_KEY = os.getenv(raw_key)
elif raw_key:
    settings.GEMINI_API_KEY = raw_key
