import re
import pdfplumber
import io
from .models import ExtractedFields, PolicyInfo, IncidentInfo, InvolvedParties, AssetDetails
from .utils import calculate_confidence, logger

def extract_text_from_txt(content: bytes) -> str:
    """Extracts text from a TXT file byte stream."""
    return content.decode("utf-8")

def extract_text_from_pdf(content: bytes) -> str:
    """Extracts text from a PDF file byte stream using pdfplumber."""
    text = ""
    try:
        with pdfplumber.open(io.BytesIO(content)) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
    except Exception as e:
        logger.error(f"Error extracting PDF: {e}")
    return text

def parse_fnol_text(text: str) -> ExtractedFields:
    """
    Parses the raw text using Regex and heuristic rules to extract relevant fields.
    """
    extracted = ExtractedFields()
    scores = {}

    # Policy Info
    # Matches patterns like "Policy Number: POL-12345"
    policy_match = re.search(r'(?i)Policy Number[\s:]+([A-Z0-9-]+)', text)
    if policy_match:
        extracted.policy_info.policy_number = policy_match.group(1).strip()
        scores["policy_number"] = calculate_confidence(extracted.policy_info.policy_number, "text")

    name_match = re.search(r'(?i)Policyholder Name[\s:]+([A-Za-z\s]+)(?:\n|$)', text)
    if name_match:
        extracted.policy_info.policyholder_name = name_match.group(1).strip()
        scores["policyholder_name"] = calculate_confidence(extracted.policy_info.policyholder_name, "text")

    dates_match = re.search(r'(?i)Effective Dates[\s:]+(.+?)(?:\n|$)', text)
    if dates_match:
        extracted.policy_info.effective_dates = dates_match.group(1).strip()
        scores["effective_dates"] = calculate_confidence(extracted.policy_info.effective_dates, "text")

    # Incident Info
    date_match = re.search(r'(?i)Incident Date[\s:]+([0-9/.-]+)', text)
    if date_match:
        extracted.incident_info.date = date_match.group(1).strip()
        scores["incident_date"] = calculate_confidence(extracted.incident_info.date, "date")

    time_match = re.search(r'(?i)Incident Time[\s:]+([0-9:]+\s*[AMPMampm]*)', text)
    if time_match:
        extracted.incident_info.time = time_match.group(1).strip()
        scores["incident_time"] = calculate_confidence(extracted.incident_info.time, "time")

    loc_match = re.search(r'(?i)Location[\s:]+(.+?)(?:\n|$)', text)
    if loc_match:
        extracted.incident_info.location = loc_match.group(1).strip()
        scores["location"] = calculate_confidence(extracted.incident_info.location, "text")

    # Attempt to grab description - multiline
    desc_match = re.search(r'(?i)Description[\s:]+(.*?)(?=\n[A-Z][a-z]+[\s:]|$)', text, re.DOTALL)
    if desc_match:
        extracted.incident_info.description = desc_match.group(1).strip().replace('\n', ' ')
        scores["description"] = calculate_confidence(extracted.incident_info.description, "text")

    # Involved Parties
    claimant_match = re.search(r'(?i)Claimant[\s:]+(.+?)(?:\n|$)', text)
    if claimant_match:
        extracted.involved_parties.claimant = claimant_match.group(1).strip()
        scores["claimant"] = calculate_confidence(extracted.involved_parties.claimant, "text")

    contact_match = re.search(r'(?i)Contact Details[\s:]+(.+?)(?:\n|$)', text)
    if contact_match:
        extracted.involved_parties.contact_details = contact_match.group(1).strip()
        scores["contact_details"] = calculate_confidence(extracted.involved_parties.contact_details, "text")

    # Asset Details
    asset_type_match = re.search(r'(?i)Asset Type[\s:]+(.+?)(?:\n|$)', text)
    if asset_type_match:
        extracted.asset_details.asset_type = asset_type_match.group(1).strip()
        scores["asset_type"] = calculate_confidence(extracted.asset_details.asset_type, "text")

    asset_id_match = re.search(r'(?i)(?:Asset ID|VIN|License Plate)[\s:]+([A-Z0-9-]+)', text)
    if asset_id_match:
        extracted.asset_details.asset_id = asset_id_match.group(1).strip()
        scores["asset_id"] = calculate_confidence(extracted.asset_details.asset_id, "text")

    damage_match = re.search(r'(?i)Estimated Damage[\s:\$]+([0-9,.]+)', text)
    if damage_match:
        try:
            val = float(damage_match.group(1).replace(',', ''))
            extracted.asset_details.estimated_damage = val
            scores["estimated_damage"] = calculate_confidence(str(val), "amount")
        except ValueError:
            pass

    # Other mandatory fields
    type_match = re.search(r'(?i)Claim Type[\s:]+(.+?)(?:\n|$)', text)
    if type_match:
        extracted.claim_type = type_match.group(1).strip().lower()
        scores["claim_type"] = calculate_confidence(extracted.claim_type, "text")

    extracted.confidence_scores = scores
    return extracted
