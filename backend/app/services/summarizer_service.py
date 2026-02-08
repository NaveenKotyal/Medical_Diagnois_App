"""
Summarizer Service.
Uses LLM to summarize medical research articles.
"""
import logging
from typing import List, Dict, Any
from langchain_core.prompts import PromptTemplate
from .llm_service import get_llm_service

logger = logging.getLogger(__name__)


class SummarizerService:
    """Service for summarizing medical texts."""
    
    SUMMARY_TEMPLATE = PromptTemplate(
        template="""You are a medical information specialist. Summarize the following medical research 
abstracts into a clear, patient-friendly summary. Focus on:

1. Key findings relevant to the patient's condition
2. Treatment approaches mentioned
3. Important precautions or considerations

Medical abstracts:
{text}

Provide a concise, easy-to-understand summary (2-3 paragraphs):""",
        input_variables=["text"]
    )
    
    @classmethod
    def summarize_articles(cls, articles: List[Dict[str, Any]], max_chars: int = 3000) -> str:
        """
        Summarize multiple PubMed articles.
        
        Args:
            articles: List of article dictionaries
            max_chars: Maximum characters to process
            
        Returns:
            Summarized text from articles
        """
        if not articles:
            return "No research articles available for summarization."
        
        try:
            # Combine article abstracts
            combined_text = cls._prepare_text(articles, max_chars)
            
            if not combined_text:
                return "No content available for summarization."
            
            llm_service = get_llm_service()
            
            # Generate prompt
            prompt = cls.SUMMARY_TEMPLATE.invoke({"text": combined_text})
            
            # Get summary
            result = llm_service.model.invoke(prompt)
            
            logger.info(f"Successfully summarized {len(articles)} articles")
            return result.content
            
        except Exception as e:
            logger.error(f"Summarization failed: {e}")
            return "Unable to generate summary at this time."
    
    @classmethod
    def _prepare_text(cls, articles: List[Dict[str, Any]], max_chars: int) -> str:
        """Prepare article text for summarization."""
        texts = []
        total_chars = 0
        
        for article in articles:
            title = article.get("title", "")
            abstract = article.get("abstract", "")
            
            article_text = f"Title: {title}\nAbstract: {abstract}\n\n"
            
            if total_chars + len(article_text) > max_chars:
                break
                
            texts.append(article_text)
            total_chars += len(article_text)
        
        return "".join(texts)
    
    @classmethod
    def summarize_text(cls, text: str) -> str:
        """
        Summarize a single text string.
        
        Args:
            text: Text to summarize
            
        Returns:
            Summarized text
        """
        if not text or len(text.strip()) < 10:
            return "Insufficient text for summarization."
        
        try:
            llm_service = get_llm_service()
            prompt = cls.SUMMARY_TEMPLATE.invoke({"text": text})
            result = llm_service.model.invoke(prompt)
            return result.content
            
        except Exception as e:
            logger.error(f"Text summarization failed: {e}")
            return "Unable to generate summary at this time."
