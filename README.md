# Autonomous Insurance Claims Processing Agent

## Overview
This is a lightweight, AI-powered FastAPI backend application designed to automate the processing of First Notice of Loss (FNOL) documents. It extracts structured data from TXT and PDF files using Regex and NLP heuristics, validates mandatory fields, and intelligently routes claims based on predefined business rules.

## Features
- **Document Processing**: Accepts both `.txt` and `.pdf` FNOL documents.
- **Data Extraction**: Extracts Policy Info, Incident Info, Involved Parties, Asset Details, and more.
- **Data Validation**: Identifies missing mandatory fields.
- **Intelligent Routing**: Applies business rules to determine claim priority and routing:
  - `Investigation Flag` (Suspicious keywords found)
  - `Manual Review` (Missing mandatory fields)
  - `Specialist Queue` (Specific claim types e.g., Injury)
  - `Fast-track` (Estimated damage below $25,000)
  - `Standard Processing` (Default fallback)
- **Explainable AI**: Provides a plain-text reasoning for the routing decision.

## Project Structure
```text
insurance-claims-agent/
│
├── app/
│   ├── main.py          # FastAPI application and endpoints
│   ├── models.py        # Pydantic data models
│   ├── extraction.py    # Document parsing logic (Regex/NLP)
│   ├── validation.py    # Missing field validation logic
│   ├── routing.py       # Business rules for routing
│   ├── utils.py         # Helper functions and logging
│   └── config.py        # Configuration and thresholds
│
├── sample_documents/    # Sample FNOL TXT and PDF files
├── tests/               # Pytest unit tests
├── requirements.txt     # Python dependencies
├── Dockerfile           # Docker container configuration
└── .env.example         # Example environment variables
```

## Setup & Installation

### Local Setup (Virtual Environment)
1. Clone the repository and navigate to the folder:
   ```bash
   cd insurance-claims-agent
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the application:
   ```bash
   uvicorn app.main:app --reload
   ```
   The API will be available at `http://127.0.0.1:8000`.

### Docker Setup
1. Build the Docker image:
   ```bash
   docker build -t claims-agent .
   ```
2. Run the container:
   ```bash
   docker run -d -p 8000:8000 claims-agent
   ```

## How to Run & API Examples

Once the server is running, you can access the Swagger UI documentation at:
`http://127.0.0.1:8000/docs`

### Example cURL Request:
```bash
curl -X 'POST' \
  'http://127.0.0.1:8000/api/v1/process_claim' \
  -H 'accept: application/json' \
  -H 'Content-Type: multipart/form-data' \
  -F 'file=@sample_documents/fnol1.txt'
```

### Example JSON Response:
```json
{
  "extractedFields": {
    "policy_info": {
      "policy_number": "POL-001",
      "policyholder_name": "Alice Smith",
      "effective_dates": "2023-05-01 to 2024-05-01"
    },
    "incident_info": {
      "date": "2023-11-20",
      "time": "08:30 AM",
      "location": "Downtown Seattle",
      "description": "While driving to work, the car ahead stopped suddenly. I applied brakes but slid on ice and hit their rear bumper. The damage looks minor."
    },
    "involved_parties": {
      "claimant": "Alice Smith",
      "third_parties": null,
      "contact_details": "alice@example.com"
    },
    "asset_details": {
      "asset_type": "2019 Toyota Camry",
      "asset_id": "VIN-123456789",
      "estimated_damage": 2000.0
    },
    "claim_type": "auto",
    "attachments": null,
    "initial_estimate": null,
    "confidence_scores": {
      "policy_number": 0.9,
      "policyholder_name": 0.9,
      "effective_dates": 0.9,
      "incident_date": 0.95,
      "incident_time": 0.9,
      "location": 0.9,
      "description": 0.9,
      "claimant": 0.9,
      "contact_details": 0.9,
      "asset_type": 0.9,
      "asset_id": 0.9,
      "estimated_damage": 0.95,
      "claim_type": 0.9
    }
  },
  "missingFields": [],
  "recommendedRoute": "Fast-track",
  "reasoning": "Claim routed to Fast-track because estimated damage ($2000.0) is below $25000.0."
}
```

## Running Tests
Run the unit tests to verify the routing logic:
```bash
pytest tests/
```

## Deployment (Render or Railway)
1. Push this repository to GitHub.
2. Link your GitHub account to Render/Railway.
3. Create a new Web Service and select the repository.
4. Set the Start Command to: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
5. Deploy!

## Future Enhancements
- **Advanced LLM Integration**: Replace regex with an LLM (e.g., OpenAI `gpt-4o-mini` or Anthropic `claude-3-haiku`) for more robust extraction on unstructured data.
- **OCR Support**: Integrate `pytesseract` to handle scanned images and non-text PDFs.
- **Database Storage**: Save extracted claims to PostgreSQL for a dashboard UI.
- **Rule Engine Configuration**: Move routing rules to a database or a JSON config file instead of hardcoded logic, allowing business users to update rules dynamically.
