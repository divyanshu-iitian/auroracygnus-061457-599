# models/threat.py

from typing import Any, Dict, List, Optional

class ThreatData:
    """Represents a piece of threat data."""
    
    def __init__(self, id: str, source_ip: str, target_ip: str, severity: int, description: str):
        self.id = id
        self.source_ip = source_ip
        self.target_ip = target_ip
        self.severity = severity
        self.description = description

class ThreatFeed:
    """Represents a feed of threat data."""
    
    def __init__(self, timestamp: int, data: List[ThreatData]):
        self.timestamp = timestamp
        self.data = data

class ThreatAlert:
    """Represents an alert generated from threat data."""
    
    def __init__(
        self,
        id: str,
        timestamp: int,
        source_ip: str,
        target_ip: str,
        severity: int,
        description: str,
        response_needed: bool = False
    ):
        self.id = id
        self.timestamp = timestamp
        self.source_ip = source_ip
        self.target_ip = target_ip
        self.severity = severity
        self.description = description
        self.response_needed = response_needed

class ThreatResponsePlan:
    """Represents a pre-defined response plan for handling a threat."""
    
    def __init__(self, id: str, name: str, steps: List[str]):
        self.id = id
        self.name = name
        self.steps = steps

# Additional classes can be added as needed to represent different aspects of threat data and responses.