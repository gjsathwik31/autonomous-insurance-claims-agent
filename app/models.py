from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any

class PolicyInfo(BaseModel):
    policy_number: Optional[str] = None
    policyholder_name: Optional[str] = None
    effective_dates: Optional[str] = None

class IncidentInfo(BaseModel):
    date: Optional[str] = None
    time: Optional[str] = None
    location: Optional[str] = None
    description: Optional[str] = None

class InvolvedParties(BaseModel):
    claimant: Optional[str] = None
    third_parties: Optional[str] = None
    contact_details: Optional[str] = None

class AssetDetails(BaseModel):
    asset_type: Optional[str] = None
    asset_id: Optional[str] = None
    estimated_damage: Optional[float] = None

class ExtractedFields(BaseModel):
    policy_info: PolicyInfo = Field(default_factory=PolicyInfo)
    incident_info: IncidentInfo = Field(default_factory=IncidentInfo)
    involved_parties: InvolvedParties = Field(default_factory=InvolvedParties)
    asset_details: AssetDetails = Field(default_factory=AssetDetails)
    claim_type: Optional[str] = None
    attachments: Optional[str] = None
    initial_estimate: Optional[str] = None
    confidence_scores: Dict[str, float] = Field(default_factory=dict)

class ClaimProcessingResponse(BaseModel):
    extractedFields: ExtractedFields
    missingFields: List[str]
    recommendedRoute: str
    reasoning: str
