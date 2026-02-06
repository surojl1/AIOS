"""
Base Agent Class
Defines the interface for all AI agents in the AIOS.
"""
from abc import ABC, abstractmethod
from typing import Dict, Any, Optional
from datetime import datetime
import logging


class AgentStatus:
    """Status constants for agents."""
    IDLE = "idle"
    WORKING = "working"
    COMPLETED = "completed"
    ERROR = "error"


class BaseAgent(ABC):
    """
    Abstract base class for all AI agents.
    Each agent should inherit from this class and implement the execute method.
    """
    
    def __init__(self, agent_id: str, model_selector=None):
        """
        Initialize the base agent.
        
        Args:
            agent_id: Unique identifier for the agent
            model_selector: Model selector instance for accessing LLMs
        """
        self.agent_id = agent_id
        self.model_selector = model_selector
        self.status = AgentStatus.IDLE
        self.logger = logging.getLogger(f"AIOS.{self.__class__.__name__}")
        self.history = []
    
    @abstractmethod
    async def execute(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """
        Execute the agent's primary function.
        
        Args:
            task: Dictionary containing task details and requirements
            
        Returns:
            Dictionary containing execution results
        """
        pass
    
    def log_activity(self, activity: str, details: Optional[Dict] = None):
        """
        Log agent activity with timestamp.
        
        Args:
            activity: Description of the activity
            details: Optional additional details
        """
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "activity": activity,
            "details": details or {}
        }
        self.history.append(log_entry)
        self.logger.info(f"{self.agent_id}: {activity}")
    
    def get_status(self) -> str:
        """Get current agent status."""
        return self.status
    
    def get_history(self) -> list:
        """Get agent activity history."""
        return self.history
    
    def reset(self):
        """Reset agent to initial state."""
        self.status = AgentStatus.IDLE
        self.history = []
