"""
Centralized LLM Service - Single source of truth for language model.
Eliminates code duplication across diagnosis and summarizer modules.
"""
import logging
from functools import lru_cache
from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
from app.config import settings

logger = logging.getLogger(__name__)


class LLMService:
    """Singleton service for managing LLM instance."""
    
    _instance = None
    _model = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialize_model()
        return cls._instance
    
    def _initialize_model(self):
        """Initialize the HuggingFace LLM."""
        try:
            logger.info(f"Initializing LLM: {settings.LLM_MODEL}")
            llm = HuggingFaceEndpoint(
                repo_id=settings.LLM_MODEL,
                temperature=settings.LLM_TEMPERATURE
            )
            self._model = ChatHuggingFace(llm=llm)
            logger.info("LLM initialized successfully")
        except Exception as e:
            logger.error(f"Failed to initialize LLM: {e}")
            raise
    
    @property
    def model(self) -> ChatHuggingFace:
        """Returns the LLM model instance."""
        return self._model
    
    def invoke(self, prompt: str) -> str:
        """
        Invoke the LLM with a prompt.
        
        Args:
            prompt: The input prompt string
            
        Returns:
            The model's response content
        """
        try:
            result = self._model.invoke(prompt)
            return result.content
        except Exception as e:
            logger.error(f"LLM invocation error: {e}")
            raise


@lru_cache()
def get_llm_service() -> LLMService:
    """Returns cached LLM service instance."""
    return LLMService()
