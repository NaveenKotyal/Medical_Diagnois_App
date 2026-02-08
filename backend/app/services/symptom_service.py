"""
Symptom Extraction Service.
Enhanced symptom detection with expanded vocabulary.
"""
import re
import logging
from typing import List, Set

logger = logging.getLogger(__name__)


class SymptomService:
    """Service for extracting medical symptoms from text."""
    
    # Expanded symptom vocabulary - grouped by category
    SYMPTOMS: Set[str] = {
        # General symptoms
        "fever", "fatigue", "weakness", "malaise", "chills", "sweating",
        "weight loss", "weight gain", "loss of appetite", "dehydration",
        
        # Pain-related
        "headache", "migraine", "pain", "chest pain", "back pain",
        "abdominal pain", "joint pain", "muscle pain", "sore throat",
        
        # Respiratory
        "cough", "shortness of breath", "wheezing", "congestion",
        "runny nose", "sneezing", "difficulty breathing", "sputum",
        
        # Gastrointestinal
        "nausea", "vomiting", "diarrhea", "constipation", "bloating",
        "heartburn", "indigestion", "stomach ache", "cramps",
        
        # Neurological
        "dizziness", "vertigo", "numbness", "tingling", "confusion",
        "memory loss", "seizure", "tremor", "blurred vision",
        
        # Skin-related
        "rash", "itching", "swelling", "bruising", "pale skin",
        "yellowing skin", "hives", "lesion",
        
        # Cardiovascular
        "palpitations", "rapid heartbeat", "slow heartbeat", "high blood pressure",
        
        # Mental health
        "anxiety", "depression", "insomnia", "stress", "mood swings",
        
        # Other common symptoms
        "ear pain", "hearing loss", "eye pain", "red eyes", "dry mouth",
        "excessive thirst", "frequent urination", "blood in urine"
    }
    
    @classmethod
    def extract_symptoms(cls, text: str) -> List[str]:
        """
        Extract symptoms from natural language text.
        
        Args:
            text: Natural language description of symptoms
            
        Returns:
            List of detected symptoms (deduplicated)
        """
        if not text:
            return []
        
        text_lower = text.lower()
        detected_symptoms = set()
        
        # Check for each known symptom
        for symptom in cls.SYMPTOMS:
            # Create regex pattern for word boundary matching
            # Handle multi-word symptoms
            pattern = r'\b' + re.escape(symptom) + r'\b'
            if re.search(pattern, text_lower):
                detected_symptoms.add(symptom)
        
        # Sort for consistent output
        result = sorted(list(detected_symptoms))
        logger.info(f"Extracted {len(result)} symptoms: {result}")
        
        return result
    
    @classmethod
    def get_available_symptoms(cls) -> List[str]:
        """Returns all recognized symptoms."""
        return sorted(list(cls.SYMPTOMS))
