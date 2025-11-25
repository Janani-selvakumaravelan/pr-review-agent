from pydantic_settings import BaseSettings
from dotenv import load_dotenv
import os

# Force load .env file
load_dotenv()

class Settings(BaseSettings):
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY")
    GITHUB_TOKEN: str = os.getenv("GITHUB_TOKEN")
    OPENAI_MODEL: str = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")

settings = Settings()
