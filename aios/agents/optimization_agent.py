"""
Optimization Agent
Optimizes and refactors code for better performance and maintainability.
"""
from typing import Dict, Any
from .base_agent import BaseAgent, AgentStatus


class OptimizationAgent(BaseAgent):
    """
    Agent specialized in code optimization and refactoring.
    """
    
    def __init__(self, model_selector=None):
        super().__init__("OptimizationAgent", model_selector)
    
    async def execute(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """
        Optimize and refactor provided code.
        
        Args:
            task: Task details including code to optimize
            
        Returns:
            Dictionary with optimized code and suggestions
        """
        self.status = AgentStatus.WORKING
        self.log_activity("Starting code optimization", task)
        
        try:
            code = task.get("code", "")
            language = task.get("language", "python")
            focus = task.get("focus", "general")  # performance, readability, memory
            
            if self.model_selector:
                prompt = self._build_optimization_prompt(code, language, focus)
                optimized_code = await self.model_selector.generate(
                    prompt=prompt,
                    task_type="optimization"
                )
                suggestions = "See optimized code for details"
            else:
                optimized_code = code
                suggestions = self._generate_optimization_suggestions(language, focus)
            
            result = {
                "success": True,
                "optimized_code": optimized_code,
                "original_code": code,
                "suggestions": suggestions,
                "language": language,
                "focus": focus
            }
            
            self.status = AgentStatus.COMPLETED
            self.log_activity("Code optimization completed", result)
            
            return result
            
        except Exception as e:
            self.status = AgentStatus.ERROR
            self.log_activity("Code optimization failed", {"error": str(e)})
            return {
                "success": False,
                "error": str(e)
            }
    
    def _build_optimization_prompt(self, code: str, language: str, focus: str) -> str:
        """Build a prompt for code optimization."""
        prompt = f"Optimize the following {language} code with focus on {focus}:\n\n"
        prompt += f"Code:\n{code}\n\n"
        prompt += "Provide:\n"
        prompt += "1. Optimized code\n"
        prompt += "2. List of improvements made\n"
        prompt += "3. Performance impact estimates\n"
        return prompt
    
    def _generate_optimization_suggestions(self, language: str, focus: str) -> str:
        """Generate general optimization suggestions."""
        suggestions = f"Optimization suggestions for {language} ({focus} focus):\n\n"
        
        general_tips = [
            "- Use appropriate data structures for better performance",
            "- Minimize nested loops and reduce time complexity",
            "- Remove redundant operations and cache results",
            "- Use language-specific idioms and best practices",
            "- Add type hints/annotations for better maintainability",
            "- Consider async operations for I/O-bound tasks",
            "- Profile code to identify bottlenecks"
        ]
        
        suggestions += "\n".join(general_tips)
        return suggestions
