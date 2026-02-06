"""
Code Generator Agent
Generates code based on user requirements using LLMs.
"""
from typing import Dict, Any
from .base_agent import BaseAgent, AgentStatus


class CodeGeneratorAgent(BaseAgent):
    """
    Agent specialized in generating code from natural language descriptions.
    """
    
    def __init__(self, model_selector=None):
        super().__init__("CodeGenerator", model_selector)
        self.supported_languages = [
            "python", "javascript", "typescript", "java", "go", 
            "rust", "c++", "ruby", "php", "swift"
        ]
    
    async def execute(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate code based on task requirements.
        
        Args:
            task: Task details including language, requirements, and description
            
        Returns:
            Dictionary with generated code and metadata
        """
        self.status = AgentStatus.WORKING
        self.log_activity("Starting code generation", task)
        
        try:
            # Extract task details
            description = task.get("description", "")
            language = task.get("language", "python")
            framework = task.get("framework")
            
            # Construct prompt for LLM
            prompt = self._build_code_prompt(description, language, framework)
            
            # Generate code using LLM
            if self.model_selector:
                generated_code = await self.model_selector.generate(
                    prompt=prompt,
                    task_type="code_generation"
                )
            else:
                # Fallback: Generate template code
                generated_code = self._generate_template_code(language, description)
            
            result = {
                "success": True,
                "code": generated_code,
                "language": language,
                "framework": framework,
                "description": description
            }
            
            self.status = AgentStatus.COMPLETED
            self.log_activity("Code generation completed", result)
            
            return result
            
        except Exception as e:
            self.status = AgentStatus.ERROR
            self.log_activity("Code generation failed", {"error": str(e)})
            return {
                "success": False,
                "error": str(e),
                "description": task.get("description", "")
            }
    
    def _build_code_prompt(self, description: str, language: str, framework: str = None) -> str:
        """Build a prompt for the LLM."""
        prompt = f"Generate {language} code for the following requirement:\n\n"
        prompt += f"{description}\n\n"
        
        if framework:
            prompt += f"Use the {framework} framework.\n\n"
        
        prompt += "Provide clean, well-commented, production-ready code."
        return prompt
    
    def _generate_template_code(self, language: str, description: str) -> str:
        """Generate template code as fallback."""
        templates = {
            "python": f'''"""
{description}
"""

def main():
    """Main function."""
    print("Hello from AIOS!")
    # TODO: Implement functionality
    pass

if __name__ == "__main__":
    main()
''',
            "javascript": f'''/**
 * {description}
 */

function main() {{
    console.log("Hello from AIOS!");
    // TODO: Implement functionality
}}

main();
''',
        }
        
        return templates.get(language, f"# {description}\n# TODO: Implement this")
