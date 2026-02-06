"""
Test suite for AIOS
"""
import pytest
import asyncio
from aios.utils.task_classifier import TaskClassifier, TaskType
from aios.agents.code_generator import CodeGeneratorAgent
from aios.agents.testing_agent import TestingAgent
from aios.agents.optimization_agent import OptimizationAgent
from aios.orchestrator.task_orchestrator import TaskOrchestrator


class TestTaskClassifier:
    """Tests for task classification."""
    
    def test_code_generation_classification(self):
        """Test code generation task classification."""
        classifier = TaskClassifier()
        result = classifier.classify("Create a Python web scraper")
        
        assert result['task_type'] == TaskType.CODE_GENERATION
        assert result['confidence'] > 0
        assert len(result['matched_keywords']) > 0
    
    def test_testing_classification(self):
        """Test testing task classification."""
        classifier = TaskClassifier()
        result = classifier.classify("Generate unit tests for my function")
        
        assert result['task_type'] == TaskType.TESTING
        assert 'test' in result['matched_keywords']
    
    def test_optimization_classification(self):
        """Test optimization task classification."""
        classifier = TaskClassifier()
        result = classifier.classify("Optimize this code for better performance")
        
        assert result['task_type'] == TaskType.OPTIMIZATION
        assert 'optimize' in result['matched_keywords'] or 'performance' in result['matched_keywords']
    
    def test_unknown_classification(self):
        """Test unknown task classification."""
        classifier = TaskClassifier()
        result = classifier.classify("xyz abc random gibberish")
        
        assert result['task_type'] == TaskType.UNKNOWN
        assert result['confidence'] == 0.0
    
    def test_language_extraction(self):
        """Test language extraction from input."""
        classifier = TaskClassifier()
        result = classifier.extract_requirements("Create a Python function")
        
        assert result['language'] == 'python'
    
    def test_framework_extraction(self):
        """Test framework extraction from input."""
        classifier = TaskClassifier()
        result = classifier.extract_requirements("Build a React application")
        
        assert result['framework'] == 'react'


@pytest.mark.asyncio
class TestAgents:
    """Tests for AI agents."""
    
    async def test_code_generator_basic(self):
        """Test basic code generation."""
        agent = CodeGeneratorAgent()
        task = {
            "description": "Create a hello world function",
            "language": "python"
        }
        
        result = await agent.execute(task)
        
        assert result['success'] == True
        assert 'code' in result
        assert result['language'] == 'python'
    
    async def test_testing_agent_basic(self):
        """Test basic test generation."""
        agent = TestingAgent()
        task = {
            "code": "def add(a, b): return a + b",
            "language": "python",
            "description": "Add function"
        }
        
        result = await agent.execute(task)
        
        assert result['success'] == True
        assert 'test_code' in result
    
    async def test_optimization_agent_basic(self):
        """Test basic optimization."""
        agent = OptimizationAgent()
        task = {
            "code": "def slow_func(): pass",
            "language": "python"
        }
        
        result = await agent.execute(task)
        
        assert result['success'] == True
        assert 'suggestions' in result


@pytest.mark.asyncio
class TestOrchestrator:
    """Tests for task orchestrator."""
    
    async def test_process_code_generation_request(self):
        """Test processing a code generation request."""
        orchestrator = TaskOrchestrator()
        result = await orchestrator.process_request("Create a Python hello world")
        
        assert 'task_type' in result
        assert 'steps' in result
        assert len(result['steps']) > 0
    
    async def test_agent_status(self):
        """Test getting agent status."""
        orchestrator = TaskOrchestrator()
        status = orchestrator.get_agent_status()
        
        assert isinstance(status, dict)
        assert len(status) > 0
    
    async def test_execution_history(self):
        """Test execution history tracking."""
        orchestrator = TaskOrchestrator()
        await orchestrator.process_request("Create a test function")
        
        history = orchestrator.get_execution_history()
        assert len(history) == 1
        assert 'user_input' in history[0]


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
