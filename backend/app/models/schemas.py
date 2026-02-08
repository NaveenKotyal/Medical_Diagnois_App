"""
Pydantic schemas for request/response validation.
"""
from pydantic import BaseModel, Field
from typing import List, Optional


class SymptomInput(BaseModel):
    """Input model for symptom description."""
    description: str = Field(
        ..., 
        min_length=3,
        max_length=2000,
        description="Natural language description of symptoms",
        examples=["I have been experiencing severe headache and fever for 2 days"]
    )

    class Config:
        json_schema_extra = {
            "example": {
                "description": "I have a mild headache and fever with some fatigue"
            }
        }


class PubMedArticle(BaseModel):
    """Model for PubMed article metadata."""
    title: str
    abstract: str
    authors: List[str]
    publication_date: str
    article_url: str


class DiagnosisResponse(BaseModel):
    """Response model for diagnosis endpoint."""
    success: bool = True
    symptoms_detected: List[str] = Field(
        default_factory=list,
        description="List of detected symptoms from input"
    )
    diagnosis: str = Field(
        default="",
        description="AI-generated diagnosis and treatment suggestions"
    )
    pubmed_articles: List[PubMedArticle] = Field(
        default_factory=list,
        description="Related PubMed research articles"
    )
    summary: str = Field(
        default="",
        description="Summarized information from research articles"
    )
    disclaimer: str = Field(
        default="This is an AI-assisted preliminary assessment. Please consult a qualified healthcare professional for proper diagnosis and treatment.",
        description="Medical disclaimer"
    )


class ErrorResponse(BaseModel):
    """Error response model."""
    success: bool = False
    error: str
    detail: Optional[str] = None
