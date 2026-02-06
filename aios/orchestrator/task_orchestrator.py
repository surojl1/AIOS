"""
Task Orchestrator
Coordinates multiple AI agents to complete complex tasks.
"""
from typing import Dict, Any, List, Optional
import asyncio
import logging
from ..utils.task_classifier import TaskClassifier, TaskType
from ..agents.code_generator import CodeGeneratorAgent
from ..agents.testing_agent import TestingAgent
from ..agents.optimization_agent import OptimizationAgent


class TaskOrchestrator:
    """
    Orchestrates the execution of tasks across multiple AI agents.
    """
    
    def __init__(self, model_selector=None):
        """
        Initialize the orchestrator with available agents.
        
        Args:
            model_selector: Model selector for LLM integration
        """
        self.model_selector = model_selector
        self.task_classifier = TaskClassifier()
        self.logger = logging.getLogger("AIOS.Orchestrator")
        
        # Initialize agents
        self.agents = {
            TaskType.CODE_GENERATION: CodeGeneratorAgent(model_selector),
            TaskType.TESTING: TestingAgent(model_selector),
            TaskType.OPTIMIZATION: OptimizationAgent(model_selector)
        }
        
        self.execution_history = []
    
    async def process_request(self, user_input: str) -> Dict[str, Any]:
        """
        Process a user request and coordinate agents to fulfill it.
        
        Args:
            user_input: Natural language request from user
            
        Returns:
            Dictionary containing results from all executed agents
        """
        self.logger.info(f"Processing request: {user_input}")
        
        # Step 1: Classify the task
        classification = self.task_classifier.classify(user_input)
        requirements = self.task_classifier.extract_requirements(user_input)
        
        self.logger.info(f"Task classified as: {classification['task_type']}")
        
        # Step 2: Execute appropriate workflow
        result = await self._execute_workflow(classification, requirements)
        
        # Step 3: Store in history
        self.execution_history.append({
            "user_input": user_input,
            "classification": classification,
            "result": result
        })
        
        return result
    
    async def _execute_workflow(
        self, 
        classification: Dict[str, Any], 
        requirements: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Execute the appropriate workflow based on task classification.
        
        Args:
            classification: Task classification result
            requirements: Extracted requirements
            
        Returns:
            Workflow execution results
        """
        task_type = classification["task_type"]
        
        # Combine classification and requirements
        task_details = {
            **requirements,
            "confidence": classification["confidence"],
            "matched_keywords": classification["matched_keywords"]
        }
        
        results = {
            "task_type": task_type.value if hasattr(task_type, 'value') else str(task_type),
            "classification": classification,
            "steps": []
        }
        
        try:
            if task_type == TaskType.CODE_GENERATION:
                # Generate code, then optionally test and optimize
                results["steps"].append(await self._execute_code_generation(task_details))
                
                # Auto-generate tests if code generation succeeded
                if results["steps"][0].get("success"):
                    test_task = {
                        "code": results["steps"][0]["code"],
                        "language": results["steps"][0]["language"],
                        "description": task_details["description"]
                    }
                    results["steps"].append(await self._execute_testing(test_task))
            
            elif task_type == TaskType.TESTING:
                results["steps"].append(await self._execute_testing(task_details))
            
            elif task_type == TaskType.OPTIMIZATION:
                results["steps"].append(await self._execute_optimization(task_details))
            
            else:
                results["steps"].append({
                    "success": False,
                    "message": f"Task type {task_type} not yet supported in MVP"
                })
        
        except Exception as e:
            self.logger.error(f"Workflow execution error: {e}")
            results["error"] = str(e)
        
        return results
    
    async def _execute_code_generation(self, task_details: Dict[str, Any]) -> Dict[str, Any]:
        """Execute code generation task."""
        agent = self.agents[TaskType.CODE_GENERATION]
        self.logger.info("Executing code generation agent")
        result = await agent.execute(task_details)
        result["agent"] = "CodeGenerator"
        return result
    
    async def _execute_testing(self, task_details: Dict[str, Any]) -> Dict[str, Any]:
        """Execute testing task."""
        agent = self.agents[TaskType.TESTING]
        self.logger.info("Executing testing agent")
        result = await agent.execute(task_details)
        result["agent"] = "TestingAgent"
        return result
    
    async def _execute_optimization(self, task_details: Dict[str, Any]) -> Dict[str, Any]:
        """Execute optimization task."""
        agent = self.agents[TaskType.OPTIMIZATION]
        self.logger.info("Executing optimization agent")
        result = await agent.execute(task_details)
        result["agent"] = "OptimizationAgent"
        return result
    
    def get_agent_status(self) -> Dict[str, str]:
        """Get status of all agents."""
        return {
            agent_type.value: agent.get_status()
            for agent_type, agent in self.agents.items()
        }
    
    def get_execution_history(self) -> List[Dict]:
        """Get history of all executed tasks."""
        return self.execution_history
