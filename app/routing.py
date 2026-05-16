from typing import Tuple, List
from .models import ExtractedFields
from .config import settings

def apply_routing_rules(fields: ExtractedFields, missing_fields: List[str]) -> Tuple[str, str]:
    """
    Applies business rules to determine claim routing.
    Priority order: Investigation Flag > Manual Review > Specialist Queue > Fast-track > Standard Processing
    Returns (route, reasoning).
    """
    desc = fields.incident_info.description or ""
    desc_lower = desc.lower()
    
    # 1. Investigation Flag
    if any(keyword in desc_lower for keyword in settings.SUSPICIOUS_KEYWORDS):
        reason = f"Claim flagged for investigation because description contains suspicious keywords."
        return "Investigation Flag", reason

    # 2. Manual Review
    if len(missing_fields) > 0:
        reason = f"Routed to Manual Review due to missing mandatory fields: {', '.join(missing_fields)}."
        return "Manual Review", reason

    # 3. Specialist Queue
    claim_type = fields.claim_type or ""
    if any(stype in claim_type for stype in settings.SPECIALIST_CLAIM_TYPES):
        reason = f"Routed to Specialist Queue because claim type is '{claim_type}'."
        return "Specialist Queue", reason

    # 4. Fast-track
    damage = fields.asset_details.estimated_damage
    if damage is not None and damage < settings.FAST_TRACK_THRESHOLD:
        reason = f"Claim routed to Fast-track because estimated damage (${damage}) is below ${settings.FAST_TRACK_THRESHOLD}."
        return "Fast-track", reason

    # 5. Standard Processing (Default)
    return "Standard Processing", "Claim routed to standard processing as it met all basic criteria without triggering flags."
