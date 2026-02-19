"""models/response.py"""

from typing import List, Optional

class ResponseAction:
    """
    Represents a response action that can be taken in response to a security incident.
    """
    
    def __init__(
        self,
        action_id: int,
        description: str,
        priority: int,
        associated_incident_id: int
    ):
        """
        Initializes the ResponseAction object with the given parameters.
        
        Args:
            action_id (int): The unique identifier for this response action.
            description (str): A description of what this action involves.
            priority (int): The urgency level of this action, ranging from 1 (low) to 5 (high).
            associated_incident_id (int): The ID of the incident that this action is associated with.
        """
        self.action_id = action_id
        self.description = description
        self.priority = priority
        self.associated_incident_id = associated_incident_id

class ResponsePlan:
    """
    Represents a detailed plan for responding to a security incident.
    """
    
    def __init__(
        self,
        plan_id: int,
        name: str,
        actions: List[ResponseAction],
    ):
        """
        Initializes the ResponsePlan object with the given parameters.
        
        Args:
            plan_id (int): The unique identifier for this response plan.
            name (str): The name of this response plan.
            actions (List[ResponseAction]): A list of actions that make up this response plan.
        """
        self.plan_id = plan_id
        self.name = name
        self.actions = actions

class ResponseLog:
    """
    Represents a log entry of a response action taken for an incident.
    """
    
    def __init__(
        self,
        log_id: int,
        timestamp: str,
        user_id: int,
        action_taken: ResponseAction
    ):
        """
        Initializes the ResponseLog object with the given parameters.
        
        Args:
            log_id (int): The unique identifier for this response log entry.
            timestamp (str): The time when the action was taken.
            user_id (int): The ID of the user who took the action.
            action_taken (ResponseAction): The specific action that was taken.
        """
        self.log_id = log_id
        self.timestamp = timestamp
        self.user_id = user_id
        self.action_taken = action_taken