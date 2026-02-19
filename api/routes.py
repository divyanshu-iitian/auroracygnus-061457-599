from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from core.threat_intelligence import ThreatIntelligenceService
from api.models import ThreatIngestionRequestModel, ThreatAnalysisResponseModel
from utils.config import get_db

router = APIRouter()

@router.post("/ingest-threat-data/", response_model=ThreatAnalysisResponseModel)
def ingest_threat_data(
    request: ThreatIngestionRequestModel,
    db: Session = Depends(get_db),
    threat_intelligence_service: ThreatIntelligenceService = Depends()
):
    """
    Ingest threat data and perform analysis.

    :param request: Threat ingestion request model.
    :type request: ThreatIngestionRequestModel
    :param db: Database session.
    :type db: Session
    :param threat_intelligence_service: Threat intelligence service.
    :type threat_intelligence_service: ThreatIntelligenceService
    :return: Threat analysis response model.
    :rtype: ThreatAnalysisResponseModel
    """
    try:
        threat_analysis_result = threat_intelligence_service.analyze_threat_data(request.data, db)
        return ThreatAnalysisResponseModel(result=threat_analysis_result)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))