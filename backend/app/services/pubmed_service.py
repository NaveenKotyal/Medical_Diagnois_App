"""
PubMed Service.
Fetches medical research articles from PubMed database.
"""
import logging
from typing import List, Dict, Any, Optional
import requests
from bs4 import BeautifulSoup
from app.config import settings

logger = logging.getLogger(__name__)


class PubMedService:
    """Service for fetching PubMed articles."""
    
    SEARCH_URL = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
    FETCH_URL = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
    HEADERS = {"User-Agent": "Mozilla/5.0 (Medical Diagnosis App)"}
    
    @classmethod
    def fetch_articles(
        cls, 
        query: str, 
        max_results: Optional[int] = None,
        use_mock_if_empty: bool = True
    ) -> List[Dict[str, Any]]:
        """
        Fetch PubMed articles related to query.
        
        Args:
            query: Search query (symptoms/conditions)
            max_results: Maximum number of articles to fetch
            use_mock_if_empty: Return mock data if no results found
            
        Returns:
            List of article metadata dictionaries
        """
        max_results = max_results or settings.PUBMED_MAX_RESULTS
        
        try:
            # Step 1: Search for article IDs
            id_list = cls._search_articles(query, max_results)
            
            if not id_list:
                logger.warning(f"No PubMed articles found for: {query}")
                return cls._get_mock_data() if use_mock_if_empty else []
            
            # Step 2: Fetch article details
            articles = cls._fetch_article_details(id_list)
            
            if not articles and use_mock_if_empty:
                return cls._get_mock_data()
                
            return articles
            
        except Exception as e:
            logger.error(f"PubMed fetch error: {e}")
            return cls._get_mock_data() if use_mock_if_empty else []
    
    @classmethod
    def _search_articles(cls, query: str, max_results: int) -> List[str]:
        """Search PubMed for article IDs."""
        params = {
            "db": "pubmed",
            "term": query,
            "retmax": max_results,
            "retmode": "json"
        }
        
        response = requests.get(
            cls.SEARCH_URL, 
            params=params, 
            headers=cls.HEADERS, 
            timeout=settings.PUBMED_TIMEOUT
        )
        response.raise_for_status()
        
        data = response.json()
        id_list = data.get("esearchresult", {}).get("idlist", [])
        logger.info(f"Found {len(id_list)} PubMed IDs for: {query}")
        
        return id_list
    
    @classmethod
    def _fetch_article_details(cls, id_list: List[str]) -> List[Dict[str, Any]]:
        """Fetch detailed article information."""
        params = {
            "db": "pubmed",
            "id": ",".join(id_list),
            "retmode": "xml"
        }
        
        response = requests.get(
            cls.FETCH_URL, 
            params=params, 
            headers=cls.HEADERS, 
            timeout=settings.PUBMED_TIMEOUT
        )
        response.raise_for_status()
        
        soup = BeautifulSoup(response.text, "lxml")
        articles_xml = soup.find_all("pubmedarticle")
        
        articles = []
        for article, pmid in zip(articles_xml, id_list):
            article_data = cls._parse_article(article, pmid)
            if article_data:
                articles.append(article_data)
        
        logger.info(f"Successfully parsed {len(articles)} articles")
        return articles
    
    @classmethod
    def _parse_article(cls, article, pmid: str) -> Dict[str, Any]:
        """Parse individual article XML."""
        try:
            # Extract title
            title_tag = article.find("articletitle")
            title = title_tag.get_text(strip=True) if title_tag else "No title available"
            
            # Extract abstract
            abstract_tag = article.find("abstract")
            abstract = abstract_tag.get_text(separator=" ", strip=True) if abstract_tag else "No abstract available"
            
            # Extract authors
            authors = cls._extract_authors(article)
            
            # Extract publication date
            pub_date = cls._extract_date(article)
            
            return {
                "title": title,
                "abstract": abstract,
                "authors": authors,
                "publication_date": pub_date,
                "article_url": f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/"
            }
        except Exception as e:
            logger.warning(f"Error parsing article {pmid}: {e}")
            return None
    
    @classmethod
    def _extract_authors(cls, article) -> List[str]:
        """Extract author names from article."""
        author_tags = article.find_all("author")
        authors = []
        
        for author in author_tags:
            last = author.find("lastname")
            fore = author.find("forename")
            
            if last and fore:
                authors.append(f"{fore.get_text()} {last.get_text()}")
            elif last:
                authors.append(last.get_text())
        
        return authors if authors else ["No authors listed"]
    
    @classmethod
    def _extract_date(cls, article) -> str:
        """Extract publication date from article."""
        date_tag = article.find("pubdate")
        
        if not date_tag:
            return "No date available"
        
        year = date_tag.find("year")
        month = date_tag.find("month")
        
        if year and month:
            return f"{month.get_text()} {year.get_text()}"
        elif year:
            return year.get_text()
        
        return "No date available"
    
    @staticmethod
    def _get_mock_data() -> List[Dict[str, Any]]:
        """Return mock data when API fails or returns empty."""
        return [{
            "title": "General Medical Information",
            "abstract": "For accurate medical diagnosis, please consult with a healthcare professional. This application provides preliminary AI-assisted assessment only.",
            "authors": ["Medical AI Assistant"],
            "publication_date": "2024",
            "article_url": "https://pubmed.ncbi.nlm.nih.gov/"
        }]
