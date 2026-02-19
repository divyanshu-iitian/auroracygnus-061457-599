# services/incident_response_service.py

from core.incident_response import IncidentResponseManager

class IncidentResponseService:
    """
    Service class for handling incident response operations.
    
    This service uses the IncidentResponseManager to perform various
    incident response actions such as planning, execution, and monitoring.
    """

    def __init__(self):
        self.incident_response_manager = IncidentResponseManager()

    def plan_incident_response(self, incident_id: str) -> dict:
        """
        Plans an incident response for a given incident.

        Args:
            incident_id (str): The ID of the incident to be responded to.

        Returns:
            dict: A dictionary containing the status and details of the planning process.
        """
        try:
            return self.incident_response_manager.plan_incident(incident_id)
        except Exception as e:
            return {"status": "error", "message": str(e)}

    def execute_incident_response(self, incident_id: str) -> dict:
        """
        Executes an incident response plan for a given incident.

        Args:
            incident_id (str): The ID of the incident whose response is to be executed.

        Returns:
            dict: A dictionary containing the status and details of the execution process.
        """
        try:
            return self.incident_response_manager.execute_incident(incident_id)
        except Exception as e:
            return {"status": "error", "message": str(e)}

    def monitor_incident(self, incident_id: str) -> dict:
        """
        Monitors the progress of an ongoing incident response for a given incident.

        Args:
            incident_id (str): The ID of the incident to be monitored.

        Returns:
            dict: A dictionary containing the status and details of the monitoring process.
        """
        try:
            return self.incident_response_manager.monitor_incident(incident_id)
        except Exception as e:
            return {"status": "error", "message": str(e)}

    def update_incident_status(self, incident_id: str, status: str) -> dict:
        """
        Updates the status of an incident.

        Args:
            incident_id (str): The ID of the incident whose status is to be updated.
            status (str): The new status for the incident.

        Returns:
            dict: A dictionary containing the status and details of the update operation.
        """
        try:
            return self.incident_response_manager.update_incident_status(incident_id, status)
        except Exception as e:
            return {"status": "error", "message": str(e)}