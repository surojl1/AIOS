"""
Multi-Model Selector
Dynamically selects and interacts with different LLMs based on task requirements.
"""
from typing import Dict, Any, Optional
import os
import logging
from enum import Enum


class ModelProvider(Enum):
    """Supported model providers."""
    OPENAI = "openai"
    ANTHROPIC = "anthropic"
    LOCAL = "local"


class MultiModelSelector:
    """
    Manages multiple LLM providers and selects the best model for each task.
    """
    
    def __init__(self, default_provider: str = "openai"):
        """
        Initialize the model selector.
        
        Args:
            default_provider: Default LLM provider to use
        """
        self.logger = logging.getLogger("AIOS.ModelSelector")
        self.default_provider = default_provider
        
        # Load API keys from environment
        self.api_keys = {
            "openai": os.getenv("OPENAI_API_KEY"),
            "anthropic": os.getenv("ANTHROPIC_API_KEY")
        }
        
        # Model preferences for different task types
        self.task_model_preferences = {
            "code_generation": {
                "preferred": "gpt-4",
                "fallback": "gpt-3.5-turbo"
            },
            "testing": {
                "preferred": "gpt-3.5-turbo",
                "fallback": "gpt-3.5-turbo"
            },
            "optimization": {
                "preferred": "gpt-4",
                "fallback": "gpt-3.5-turbo"
            }
        }
        
        self._initialize_clients()
    
    def _initialize_clients(self):
        """Initialize LLM client libraries."""
        self.clients = {}
        
        # Initialize OpenAI client if API key available
        if self.api_keys.get("openai"):
            try:
                import openai
                self.clients["openai"] = openai
                openai.api_key = self.api_keys["openai"]
                self.logger.info("OpenAI client initialized")
            except ImportError:
                self.logger.warning("OpenAI library not installed")
        
        # Initialize Anthropic client if API key available
        if self.api_keys.get("anthropic"):
            try:
                import anthropic
                self.clients["anthropic"] = anthropic.Anthropic(
                    api_key=self.api_keys["anthropic"]
                )
                self.logger.info("Anthropic client initialized")
            except ImportError:
                self.logger.warning("Anthropic library not installed")
    
    async def generate(
        self, 
        prompt: str, 
        task_type: str = "code_generation",
        provider: Optional[str] = None
    ) -> str:
        """
        Generate text using the appropriate LLM.
        
        Args:
            prompt: Input prompt for the LLM
            task_type: Type of task (code_generation, testing, optimization)
            provider: Specific provider to use (optional)
            
        Returns:
            Generated text from the LLM
        """
        provider = provider or self.default_provider
        
        # Check if provider is available
        if provider not in self.clients:
            self.logger.warning(f"Provider {provider} not available, using fallback")
            return self._fallback_generation(prompt, task_type)
        
        try:
            if provider == "openai":
                return await self._generate_openai(prompt, task_type)
            elif provider == "anthropic":
                return await self._generate_anthropic(prompt, task_type)
            else:
                return self._fallback_generation(prompt, task_type)
        
        except Exception as e:
            self.logger.error(f"Generation failed: {e}")
            return self._fallback_generation(prompt, task_type)
    
    async def _generate_openai(self, prompt: str, task_type: str) -> str:
        """Generate using OpenAI models."""
        import openai
        
        model = self.task_model_preferences.get(task_type, {}).get("preferred", "gpt-3.5-turbo")
        
        try:
            response = openai.ChatCompletion.create(
                model=model,
                messages=[
                    {"role": "system", "content": "You are an expert software developer and architect."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=2000
            )
            
            return response.choices[0].message.content
        
        except Exception as e:
            self.logger.error(f"OpenAI generation error: {e}")
            # Try fallback model
            fallback_model = self.task_model_preferences.get(task_type, {}).get("fallback")
            if fallback_model and fallback_model != model:
                response = openai.ChatCompletion.create(
                    model=fallback_model,
                    messages=[
                        {"role": "system", "content": "You are an expert software developer."},
                        {"role": "user", "content": prompt}
                    ],
                    temperature=0.7,
                    max_tokens=2000
                )
                return response.choices[0].message.content
            raise
    
    async def _generate_anthropic(self, prompt: str, task_type: str) -> str:
        """Generate using Anthropic models."""
        client = self.clients["anthropic"]
        
        try:
            message = client.messages.create(
                model="claude-3-sonnet-20240229",
                max_tokens=2000,
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )
            
            return message.content[0].text
        
        except Exception as e:
            self.logger.error(f"Anthropic generation error: {e}")
            raise
    
    def _fallback_generation(self, prompt: str, task_type: str) -> str:
        """
        Fallback generation when no LLM is available.
        Returns a placeholder response.
        """
        self.logger.warning("Using fallback generation - no LLM available")
        
        return f"""# Generated Code (Fallback Mode)
# LLM integration not configured. Set OPENAI_API_KEY or ANTHROPIC_API_KEY environment variable.
# Task type: {task_type}
# Prompt: {prompt[:100]}...

# TODO: Configure LLM API keys to enable AI-powered code generation
def placeholder():
    '''
    This is a placeholder generated because no LLM is configured.
    Please set up API keys to enable AI-powered generation.
    '''
    pass
"""
    
    def get_available_providers(self) -> list:
        """Get list of available providers."""
        return list(self.clients.keys())
