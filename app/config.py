import os

class Settings:
    PROJECT_NAME = "Autonomous Insurance Claims Processing Agent"
    VERSION = "1.0.0"
    API_PREFIX = "/api/v1"
    
    # Thresholds for routing
    FAST_TRACK_THRESHOLD = 25000.0
    
    # Suspicious keywords for investigation flag
    SUSPICIOUS_KEYWORDS = ["fraud", "inconsistent", "staged", "suspicious", "fake"]
    
    # Specialist queue mapping
    SPECIALIST_CLAIM_TYPES = ["injury", "medical", "fatality"]

settings = Settings()
