import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}

def test_process_claim_txt_fast_track():
    content = b"""
    Policy Number: POL-123
    Policyholder Name: John Doe
    Effective Dates: 2023-01-01 to 2024-01-01
    Incident Date: 2023-10-15
    Incident Time: 14:00 PM
    Location: New York
    Description: I rear-ended another car at a stop light. Minor bumper damage.
    Claimant: John Doe
    Asset Type: Vehicle
    Asset ID: VIN-999
    Estimated Damage: $5000.00
    Claim Type: Auto
    """
    files = {"file": ("test.txt", content, "text/plain")}
    response = client.post("/api/v1/process_claim", files=files)
    assert response.status_code == 200
    data = response.json()
    assert data["recommendedRoute"] == "Fast-track"
    assert "below $25000" in data["reasoning"]
    assert len(data["missingFields"]) == 0

def test_process_claim_missing_fields():
    # Missing Policyholder Name and Estimated Damage
    content = b"""
    Policy Number: POL-123
    Incident Date: 2023-10-15
    Description: Accident.
    Claimant: John Doe
    Claim Type: Auto
    """
    files = {"file": ("test.txt", content, "text/plain")}
    response = client.post("/api/v1/process_claim", files=files)
    assert response.status_code == 200
    data = response.json()
    assert data["recommendedRoute"] == "Manual Review"
    assert "Policyholder Name" in data["missingFields"]
    assert "Estimated Damage" in data["missingFields"]

def test_process_claim_investigation():
    content = b"""
    Policy Number: POL-123
    Policyholder Name: Jane Doe
    Incident Date: 2023-10-15
    Description: The details are inconsistent and it might be staged.
    Claimant: Jane Doe
    Estimated Damage: $15000.00
    Claim Type: Auto
    """
    files = {"file": ("test.txt", content, "text/plain")}
    response = client.post("/api/v1/process_claim", files=files)
    assert response.status_code == 200
    data = response.json()
    assert data["recommendedRoute"] == "Investigation Flag"
    assert "suspicious keywords" in data["reasoning"]

def test_process_claim_specialist():
    content = b"""
    Policy Number: POL-123
    Policyholder Name: Jim Bob
    Incident Date: 2023-10-15
    Description: Fell off a ladder at work.
    Claimant: Jim Bob
    Estimated Damage: $30000.00
    Claim Type: injury
    """
    files = {"file": ("test.txt", content, "text/plain")}
    response = client.post("/api/v1/process_claim", files=files)
    assert response.status_code == 200
    data = response.json()
    assert data["recommendedRoute"] == "Specialist Queue"
    assert "injury" in data["reasoning"]
