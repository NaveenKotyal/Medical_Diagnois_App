"""
Configuration management for the Medical Diagnosis App.
Centralizes all settings and environment variables.
"""
import os
from dotenv import load_dotenv
from functools import lru_cache

load_dotenv()


class Settings:
    """Application settings loaded from environment variables."""
    
    # API Settings
    APP_NAME: str = "CliniSight AI - Medical Diagnosis Assistant"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = os.getenv("DEBUG", "False").lower() == "true"
    
    # LLM Settings
    HUGGINGFACE_API_TOKEN: str = os.getenv("HUGGINGFACEHUB_API_TOKEN", "")
    LLM_MODEL: str = os.getenv("LLM_MODEL", "Qwen/Qwen2.5-7B-Instruct")
    LLM_TEMPERATURE: float = float(os.getenv("LLM_TEMPERATURE", "0.1"))
    
    # PubMed Settings
    PUBMED_MAX_RESULTS: int = int(os.getenv("PUBMED_MAX_RESULTS", "3"))
    PUBMED_TIMEOUT: int = int(os.getenv("PUBMED_TIMEOUT", "10"))
    
    # CORS Settings
    CORS_ORIGINS: list = ["*"]


@lru_cache()
def get_settings() -> Settings:
    """Returns cached settings instance."""
    return Settings()


settings = get_settings()
