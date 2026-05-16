from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import JSONResponse
import logging

from .models import ClaimProcessingResponse
from .extraction import extract_text_from_txt, extract_text_from_pdf, parse_fnol_text
from .validation import validate_mandatory_fields
from .routing import apply_routing_rules
from .config import settings

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description="API for processing First Notice of Loss (FNOL) documents and routing insurance claims."
)

logger = logging.getLogger("ClaimsAgent")

@app.post("/api/v1/process_claim", response_model=ClaimProcessingResponse)
async def process_claim(file: UploadFile = File(...)):
    """
    Upload a TXT or PDF FNOL document.
    The system extracts fields, validates them, and determines the routing.
    """
    if file.content_type not in ["text/plain", "application/pdf"]:
        raise HTTPException(status_code=400, detail="Only TXT and PDF files are supported.")
        
    try:
        content = await file.read()
        
        # 1. Read & Extract text
        if file.content_type == "text/plain":
            text = extract_text_from_txt(content)
        else:
            text = extract_text_from_pdf(content)
            
        if not text.strip():
            raise HTTPException(status_code=400, detail="Could not extract text from document.")
            
        # 2. Extract structured fields
        extracted_fields = parse_fnol_text(text)
        
        # 3. Validate mandatory fields
        missing_fields = validate_mandatory_fields(extracted_fields)
        
        # 4 & 5. Apply routing rules & generate reasoning
        route, reasoning = apply_routing_rules(extracted_fields, missing_fields)
        
        # 6 & 7. Return JSON response
        response = ClaimProcessingResponse(
            extractedFields=extracted_fields,
            missingFields=missing_fields,
            recommendedRoute=route,
            reasoning=reasoning
        )
        
        return response

    except Exception as e:
        logger.error(f"Error processing claim: {e}")
        raise HTTPException(status_code=500, detail="Internal server error during document processing.")

@app.get("/health")
def health_check():
    return {"status": "healthy"}
