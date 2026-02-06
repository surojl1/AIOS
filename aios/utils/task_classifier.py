"""
Task Classifier Module
Classifies user input into specific task categories.
"""
from enum import Enum
from typing import Dict, List
import re


class TaskType(Enum):
    """Enumeration of supported task types."""
    CODE_GENERATION = "code_generation"
    TESTING = "testing"
    OPTIMIZATION = "optimization"
    DEPLOYMENT = "deployment"
    DEBUGGING = "debugging"
    DOCUMENTATION = "documentation"
    UNKNOWN = "unknown"


class TaskClassifier:
    """
    Classifies user requests into task types using keyword matching
    and pattern recognition.
    """
    
    def __init__(self):
        self.task_keywords = {
            TaskType.CODE_GENERATION: [
                "create", "build", "generate", "write", "develop", "implement",
                "code", "function", "class", "module", "app", "application",
                "program", "script", "make"
            ],
            TaskType.TESTING: [
                "test", "unit test", "integration test", "validate", "verify",
                "check", "assert", "test case", "coverage", "pytest"
            ],
            TaskType.OPTIMIZATION: [
                "optimize", "improve", "refactor", "enhance", "performance",
                "speed up", "efficiency", "faster", "reduce", "memory"
            ],
            TaskType.DEPLOYMENT: [
                "deploy", "publish", "release", "launch", "production",
                "container", "docker", "kubernetes", "ci/cd", "pipeline"
            ],
            TaskType.DEBUGGING: [
                "debug", "fix", "error", "bug", "issue", "problem",
                "troubleshoot", "resolve", "crash", "exception"
            ],
            TaskType.DOCUMENTATION: [
                "document", "documentation", "readme", "docs", "explain",
                "describe", "comment", "docstring", "guide", "tutorial"
            ]
        }
    
    def classify(self, user_input: str) -> Dict:
        """
        Classify a user input string into a task type.
        
        Args:
            user_input: The user's natural language input
            
        Returns:
            Dict containing task_type, confidence, and matched_keywords
        """
        user_input_lower = user_input.lower()
        
        # Count keyword matches for each task type
        task_scores = {}
        matched_keywords = {}
        
        for task_type, keywords in self.task_keywords.items():
            score = 0
            matches = []
            for keyword in keywords:
                if keyword in user_input_lower:
                    score += 1
                    matches.append(keyword)
            
            task_scores[task_type] = score
            matched_keywords[task_type] = matches
        
        # Find the task type with the highest score
        max_score = max(task_scores.values())
        
        if max_score == 0:
            return {
                "task_type": TaskType.UNKNOWN,
                "confidence": 0.0,
                "matched_keywords": [],
                "user_input": user_input
            }
        
        # Get task type with highest score
        classified_task = max(task_scores, key=task_scores.get)
        confidence = min(max_score / 3.0, 1.0)  # Normalize confidence
        
        return {
            "task_type": classified_task,
            "confidence": confidence,
            "matched_keywords": matched_keywords[classified_task],
            "user_input": user_input
        }
    
    def extract_requirements(self, user_input: str) -> Dict:
        """
        Extract specific requirements from user input.
        
        Args:
            user_input: The user's natural language input
            
        Returns:
            Dict containing extracted requirements like language, framework, etc.
        """
        requirements = {
            "language": None,
            "framework": None,
            "description": user_input
        }
        
        # Detect programming languages
        languages = ["python", "javascript", "java", "c++", "go", "rust", 
                    "typescript", "ruby", "php", "swift", "kotlin"]
        for lang in languages:
            if lang in user_input.lower():
                requirements["language"] = lang
                break
        
        # Detect frameworks
        frameworks = ["react", "vue", "angular", "django", "flask", 
                     "fastapi", "express", "spring", "rails"]
        for framework in frameworks:
            if framework in user_input.lower():
                requirements["framework"] = framework
                break
        
        return requirements
