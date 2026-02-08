"""
CliniSight AI - MCP (Model Context Protocol) Tool
Enables AI assistants to use the medical diagnosis functionality.
"""
import sys
import os

# Add backend to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

from mcp.server.fastmcp import FastMCP
from backend.app.services import (
    SymptomService,
    DiagnosisService,
    PubMedService,
    SummarizerService
)

mcp = FastMCP("CliniSight AI")


@mcp.tool()
async def clinisight_diagnosis(symptom_text: str) -> dict:
    """
    Analyze symptoms and provide medical diagnosis with research support.
    
    Args:
        symptom_text: Natural language description of symptoms
        
    Returns:
        Dictionary containing symptoms, diagnosis, research articles, and summary
    """
    # Extract symptoms
    symptoms = SymptomService.extract_symptoms(symptom_text)
    
    # Get AI diagnosis
    diagnosis = DiagnosisService.get_diagnosis(
        symptoms if symptoms else [symptom_text]
    )
    
    # Fetch PubMed articles
    search_query = " ".join(symptoms) if symptoms else symptom_text[:100]
    articles = PubMedService.fetch_articles(search_query)
    
    # Summarize research
    summary = SummarizerService.summarize_articles(articles)
    
    return {
        "symptoms_detected": symptoms,
        "diagnosis": diagnosis,
        "pubmed_articles": articles,
        "research_summary": summary,
        "disclaimer": "This is an AI-assisted preliminary assessment. Please consult a healthcare professional."
    }


@mcp.tool()
async def get_symptom_list() -> dict:
    """
    Get list of all recognized symptoms.
    
    Returns:
        Dictionary with available symptoms and count
    """
    symptoms = SymptomService.get_available_symptoms()
    return {
        "symptoms": symptoms,
        "total": len(symptoms)
    }


if __name__ == "__main__":
    mcp.run(transport="stdio")