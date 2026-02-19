# models/threat.py
from pydantic import BaseModel

class Threat(BaseModel):
    id: int
    name: str
    description: str
    severity: int
    source_ip: str
    target_ip: str
    timestamp: str

# models/incident.py
from pydantic import BaseModel
from typing import List, Optional

class Incident(BaseModel):
    id: int
    threat_id: int
    status: str
    response_plan_id: Optional[int]
    description: Optional[str]

# models/response.py
from pydantic import BaseModel

class ResponsePlan(BaseModel):
    id: int
    name: str
    steps: List[str]