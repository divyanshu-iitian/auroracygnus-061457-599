# models/incident.py

from typing import Optional, List
from pydantic import BaseModel, validator

class Incident(BaseModel):
    id: int
    title: str
    description: str
    severity: str
    status: str
    timestamp: float
    source_ip: Optional[str] = None
    destination_ip: Optional[str] = None
    user_agent: Optional[str] = None

    class Config:
        orm_mode = True

class IncidentCreate(Incident):
    title: str
    description: str
    severity: str
    status: str
    timestamp: float
    source_ip: Optional[str] = None
    destination_ip: Optional[str] = None
    user_agent: Optional[str] = None

class IncidentUpdate(IncidentCreate):
    id: int

class IncidentDelete(BaseModel):
    id: int

class IncidentSearch(BaseModel):
    query: str
    page: Optional[int] = 1
    size: Optional[int] = 10

class IncidentList(BaseModel):
    incidents: List[Incident]
    total: int

# models/threat.py (Assuming threat data model is similar to incident for simplicity)

from typing import Optional, List
from pydantic import BaseModel, validator

class Threat(BaseModel):
    id: int
    title: str
    description: str
    severity: str
    status: str
    timestamp: float
    source_ip: Optional[str] = None
    destination_ip: Optional[str] = None
    user_agent: Optional[str] = None

    class Config:
        orm_mode = True

class ThreatCreate(Threat):
    title: str
    description: str
    severity: str
    status: str
    timestamp: float
    source_ip: Optional[str] = None
    destination_ip: Optional[str] = None
    user_agent: Optional[str] = None

class ThreatUpdate(ThreatCreate):
    id: int

class ThreatDelete(BaseModel):
    id: int

class ThreatSearch(BaseModel):
    query: str
    page: Optional[int] = 1
    size: Optional[int] = 10

class ThreatList(BaseModel):
    threats: List[Threat]
    total: int