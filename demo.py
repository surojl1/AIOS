"""
Quick Demo of AIOS
Demonstrates key features without requiring API keys.
"""
import asyncio
from aios.utils.task_classifier import TaskClassifier, TaskType
from aios.orchestrator.task_orchestrator import TaskOrchestrator


def print_header(title):
    """Print a formatted header."""
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70 + "\n")


async def demo_task_classification():
    """Demonstrate task classification."""
    print_header("DEMO 1: Task Classification")
    
    classifier = TaskClassifier()
    
    test_cases = [
        "Create a Python web scraper for news articles",
        "Generate unit tests for my calculator class",
        "Optimize this SQL query for better performance",
        "Deploy my application to AWS",
        "Fix the bug in my authentication module",
        "Write documentation for the API endpoints"
    ]
    
    print("Testing various user inputs:\n")
    for i, user_input in enumerate(test_cases, 1):
        result = classifier.classify(user_input)
        requirements = classifier.extract_requirements(user_input)
        
        print(f"{i}. Input: \"{user_input}\"")
        print(f"   ├─ Task Type: {result['task_type'].value}")
        print(f"   ├─ Confidence: {result['confidence']:.2f}")
        print(f"   ├─ Keywords: {', '.join(result['matched_keywords'][:3])}")
        if requirements['language']:
            print(f"   └─ Language: {requirements['language']}")
        print()


async def demo_code_generation():
    """Demonstrate code generation workflow."""
    print_header("DEMO 2: Code Generation Workflow")
    
    orchestrator = TaskOrchestrator()
    
    print("Request: Generate a Python function to reverse a string\n")
    print("Processing...\n")
    
    result = await orchestrator.process_request(
        "Create a Python function to reverse a string"
    )
    
    print(f"Task Type: {result['task_type']}")
    print(f"Number of Steps: {len(result['steps'])}\n")
    
    for i, step in enumerate(result['steps'], 1):
        print(f"Step {i}: {step.get('agent', 'Unknown')}")
        print(f"Status: {'✓ Success' if step.get('success') else '✗ Failed'}")
        
        if step.get('success'):
            if 'code' in step:
                print(f"\nGenerated Code ({step.get('language', 'unknown')}):")
                print("-" * 60)
                print(step['code'])
                print("-" * 60)
            
            if 'test_code' in step:
                print(f"\nGenerated Tests:")
                print("-" * 60)
                print(step['test_code'])
                print("-" * 60)
        print()


async def demo_agent_coordination():
    """Demonstrate agent coordination."""
    print_header("DEMO 3: Multi-Agent Coordination")
    
    orchestrator = TaskOrchestrator()
    
    print("Request: Build a calculator class with add and multiply methods\n")
    print("This will trigger multiple agents:\n")
    print("  1. Code Generator Agent - Creates the calculator class")
    print("  2. Testing Agent - Generates unit tests automatically\n")
    
    result = await orchestrator.process_request(
        "Build a Python calculator class with add and multiply methods"
    )
    
    print(f"\nExecution Summary:")
    print(f"├─ Total Steps: {len(result['steps'])}")
    print(f"├─ Task Type: {result['task_type']}")
    print(f"└─ Status: {'All Successful' if all(s.get('success') for s in result['steps']) else 'Some Failed'}\n")
    
    for i, step in enumerate(result['steps'], 1):
        agent_name = step.get('agent', 'Unknown')
        status = '✓' if step.get('success') else '✗'
        print(f"  Step {i}: {status} {agent_name}")


async def demo_system_status():
    """Demonstrate system monitoring."""
    print_header("DEMO 4: System Status & Monitoring")
    
    orchestrator = TaskOrchestrator()
    
    # Execute a few tasks
    await orchestrator.process_request("Create a hello world function")
    await orchestrator.process_request("Optimize this code")
    
    # Show agent status
    print("Agent Status:")
    status = orchestrator.get_agent_status()
    for agent, state in status.items():
        print(f"  {agent:25} : {state}")
    
    # Show execution history
    print("\nExecution History:")
    history = orchestrator.get_execution_history()
    for i, entry in enumerate(history, 1):
        print(f"  {i}. {entry['user_input']}")
        print(f"     └─ Type: {entry['classification']['task_type'].value}")


async def demo_features_summary():
    """Show features summary."""
    print_header("AIOS MVP Features Summary")
    
    features = [
        ("✓", "Task Classification", "Automatically identifies task types from natural language"),
        ("✓", "Code Generation", "Generates code in multiple languages (Python, JavaScript, etc.)"),
        ("✓", "Test Generation", "Creates comprehensive unit tests automatically"),
        ("✓", "Code Optimization", "Provides optimization suggestions and refactoring"),
        ("✓", "Multi-Agent System", "Coordinates multiple specialized agents"),
        ("✓", "LLM Integration", "Supports OpenAI and Anthropic APIs"),
        ("✓", "Fallback Mode", "Works without API keys using templates"),
        ("✓", "Interactive CLI", "User-friendly command-line interface"),
        ("✓", "Extensible", "Easy to add new agents and capabilities"),
    ]
    
    print("Current MVP includes:\n")
    for check, feature, description in features:
        print(f"  {check} {feature:20} - {description}")
    
    print("\n\nFuture Enhancements:")
    future = [
        "Deployment Agent",
        "Debugging Agent",
        "Documentation Generator",
        "Web Interface",
        "CI/CD Integration",
        "Knowledge Base with Learning"
    ]
    
    for item in future:
        print(f"  ○ {item}")


async def main():
    """Run all demos."""
    print("\n" + "=" * 70)
    print("  🤖 AIOS - AI Operating System Demo")
    print("  MVP Version 0.1.0")
    print("=" * 70)
    
    try:
        await demo_task_classification()
        await demo_code_generation()
        await demo_agent_coordination()
        await demo_system_status()
        await demo_features_summary()
        
        print("\n" + "=" * 70)
        print("  Demo Completed Successfully! 🎉")
        print("  Run 'python main.py' to start the interactive CLI")
        print("=" * 70 + "\n")
    
    except KeyboardInterrupt:
        print("\n\nDemo interrupted by user.")
    except Exception as e:
        print(f"\n\nError during demo: {e}")


if __name__ == "__main__":
    asyncio.run(main())
