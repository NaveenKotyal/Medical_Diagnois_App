"""
Diagnosis API Router.
Handles all diagnosis-related endpoints.
"""
import logging
from fastapi import APIRouter, HTTPException
from app.models.schemas import SymptomInput, DiagnosisResponse, ErrorResponse
from app.services import (
    SymptomService,
    DiagnosisService,
    PubMedService,
    SummarizerService
)

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api", tags=["Diagnosis"])


@router.post(
    "/diagnosis",
    response_model=DiagnosisResponse,
    responses={
        200: {"description": "Successful diagnosis"},
        400: {"model": ErrorResponse, "description": "Invalid input"},
        500: {"model": ErrorResponse, "description": "Server error"}
    },
    summary="Get AI-Assisted Medical Diagnosis",
    description="Analyzes symptoms and provides preliminary medical assessment with research articles"
)
async def get_diagnosis(data: SymptomInput) -> DiagnosisResponse:
    """
    Process symptoms and return comprehensive diagnosis.
    
    - Extracts symptoms from natural language
    - Generates AI-powered diagnosis
    - Fetches relevant PubMed research
    - Summarizes medical literature
    """
    try:
        logger.info(f"Processing diagnosis request: {data.description[:50]}...")
        
        # Step 1: Extract symptoms
        symptoms = SymptomService.extract_symptoms(data.description)
        
        if not symptoms:
            # Try to use the full description for diagnosis
            logger.warning("No specific symptoms detected, using full description")
        
        # Step 2: Get AI diagnosis
        diagnosis = DiagnosisService.get_diagnosis(
            symptoms if symptoms else [data.description]
        )
        
        # Step 3: Fetch PubMed articles
        search_query = " ".join(symptoms) if symptoms else data.description[:100]
        articles = PubMedService.fetch_articles(search_query)
        
        # Step 4: Summarize articles
        summary = SummarizerService.summarize_articles(articles)
        
        return DiagnosisResponse(
            success=True,
            symptoms_detected=symptoms,
            diagnosis=diagnosis,
            pubmed_articles=articles,
            summary=summary
        )
        
    except Exception as e:
        logger.error(f"Diagnosis endpoint error: {e}")
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


@router.get(
    "/symptoms",
    summary="Get Available Symptoms",
    description="Returns list of all recognized symptoms"
)
async def get_available_symptoms():
    """Return list of all symptoms the system can detect."""
    return {
        "symptoms": SymptomService.get_available_symptoms(),
        "total": len(SymptomService.SYMPTOMS)
    }


@router.get(
    "/health",
    summary="Health Check",
    description="Check if the API is running"
)
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "CliniSight AI"}
