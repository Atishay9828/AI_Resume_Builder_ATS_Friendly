import os
from pydantic import BaseSettings

class Settings(BaseSettings):
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")
    DATA_DIR: str = "data"
    PROMPTS_DIR: str = "prompts"
    OUTPUT_DIR: str = "outputs"
    
    class Config:
        env_file = ".env"

settings = Settings()
