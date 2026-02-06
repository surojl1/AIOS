"""
Testing Agent
Generates and executes tests for code.
"""
from typing import Dict, Any
from .base_agent import BaseAgent, AgentStatus


class TestingAgent(BaseAgent):
    """
    Agent specialized in generating and running tests.
    """
    
    def __init__(self, model_selector=None):
        super().__init__("TestingAgent", model_selector)
    
    async def execute(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate and execute tests for provided code.
        
        Args:
            task: Task details including code to test and language
            
        Returns:
            Dictionary with test results
        """
        self.status = AgentStatus.WORKING
        self.log_activity("Starting test generation", task)
        
        try:
            code = task.get("code", "")
            language = task.get("language", "python")
            description = task.get("description", "")
            
            # Generate test code
            if self.model_selector:
                prompt = self._build_test_prompt(code, language, description)
                test_code = await self.model_selector.generate(
                    prompt=prompt,
                    task_type="testing"
                )
            else:
                test_code = self._generate_template_tests(language, description)
            
            result = {
                "success": True,
                "test_code": test_code,
                "language": language,
                "coverage": "Not measured (MVP)",
                "tests_passed": "Not executed (MVP)"
            }
            
            self.status = AgentStatus.COMPLETED
            self.log_activity("Test generation completed", result)
            
            return result
            
        except Exception as e:
            self.status = AgentStatus.ERROR
            self.log_activity("Test generation failed", {"error": str(e)})
            return {
                "success": False,
                "error": str(e)
            }
    
    def _build_test_prompt(self, code: str, language: str, description: str) -> str:
        """Build a prompt for generating tests."""
        prompt = f"Generate comprehensive unit tests for the following {language} code:\n\n"
        prompt += f"Code:\n{code}\n\n"
        prompt += f"Description: {description}\n\n"
        prompt += "Include edge cases and use appropriate testing frameworks."
        return prompt
    
    def _generate_template_tests(self, language: str, description: str) -> str:
        """Generate template test code."""
        templates = {
            "python": f'''"""
Test cases for: {description}
"""
import pytest


def test_basic_functionality():
    """Test basic functionality."""
    # TODO: Add test implementation
    assert True


def test_edge_cases():
    """Test edge cases."""
    # TODO: Add edge case tests
    pass


def test_error_handling():
    """Test error handling."""
    # TODO: Add error handling tests
    pass
''',
            "javascript": f'''/**
 * Test cases for: {description}
 */

describe('Main functionality', () => {{
    test('should work correctly', () => {{
        // TODO: Add test implementation
        expect(true).toBe(true);
    }});
    
    test('should handle edge cases', () => {{
        // TODO: Add edge case tests
    }});
}});
'''
        }
        
        return templates.get(language, f"# Tests for: {description}\n# TODO: Implement tests")
