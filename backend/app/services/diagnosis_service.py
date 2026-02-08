"""
Diagnosis Service.
Uses LLM to generate medical diagnosis based on symptoms.
"""
import logging
from typing import List
from langchain_core.prompts import PromptTemplate
from .llm_service import get_llm_service

logger = logging.getLogger(__name__)


class DiagnosisService:
    """Service for generating medical diagnoses using LLM."""
    
    DIAGNOSIS_TEMPLATE = PromptTemplate(
        template="""You are an experienced medical AI assistant. Based on the following symptoms, 
provide a preliminary assessment including:

1. **Possible Conditions**: List 2-3 most likely conditions
2. **Recommended Actions**: Immediate steps the patient should take
3. **When to Seek Emergency Care**: Red flags to watch for
4. **General Recommendations**: Lifestyle and home care tips

Patient's reported symptoms: {symptoms}

Important: Always remind the patient to consult a healthcare professional for proper diagnosis.

Provide a structured, easy-to-understand response:""",
        input_variables=["symptoms"]
    )
    
    @classmethod
    def get_diagnosis(cls, symptoms: List[str]) -> str:
        """
        Generate a diagnosis based on provided symptoms.
        
        Args:
            symptoms: List of detected symptoms
            
        Returns:
            AI-generated diagnosis and recommendations
        """
        if not symptoms:
            return "No symptoms detected. Please describe your symptoms in more detail."
        
        try:
            llm_service = get_llm_service()
            
            # Format symptoms as comma-separated string
            formatted_symptoms = ", ".join(symptoms)
            
            # Generate prompt
            prompt = cls.DIAGNOSIS_TEMPLATE.format(symptoms=formatted_symptoms)
            
            # Get LLM response
            result = llm_service.invoke(prompt)
            
            logger.info(f"Generated diagnosis for symptoms: {formatted_symptoms}")
            return result
            
        except Exception as e:
            logger.error(f"Diagnosis generation failed: {e}")
            return f"Unable to generate diagnosis at this time. Please try again later."
