from typing import List
from .models import ExtractedFields

def validate_mandatory_fields(fields: ExtractedFields) -> List[str]:
    """
    Checks the extracted fields against mandatory requirements.
    Returns a list of missing field names.
    """
    missing = []
    
    # Check Policy Info
    if not fields.policy_info.policy_number:
        missing.append("Policy Number")
    if not fields.policy_info.policyholder_name:
        missing.append("Policyholder Name")
        
    # Check Incident Info
    if not fields.incident_info.date:
        missing.append("Incident Date")
    if not fields.incident_info.description:
        missing.append("Incident Description")
        
    # Check Involved Parties
    if not fields.involved_parties.claimant:
        missing.append("Claimant Name")
        
    # Check Asset Details
    if fields.asset_details.estimated_damage is None:
        missing.append("Estimated Damage")
        
    # Check Claim Type
    if not fields.claim_type:
        missing.append("Claim Type")

    return missing
