import logging
from pydantic import BaseModel
from typing import Dict, Any

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger("ClaimsAgent")

def calculate_confidence(extracted_text: str, field_type: str) -> float:
    """
    A dummy confidence score generator based on field presence and basic heuristics.
    In a real-world scenario, this would come from the ML model's output probabilities.
    """
    if not extracted_text:
        return 0.0
        
    score = 0.9  # Baseline confidence for found items using regex
    
    if field_type == "amount" and "$" in extracted_text:
        score = 0.95
    elif field_type == "date" and len(extracted_text) >= 8:
        score = 0.95
    
    return round(score, 2)
