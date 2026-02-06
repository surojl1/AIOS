"""
Example usage of AIOS
Demonstrates how to use the AIOS programmatically.
"""
import asyncio
from aios.orchestrator.task_orchestrator import TaskOrchestrator
from aios.models.model_selector import MultiModelSelector


async def example_code_generation():
    """Example: Generate code using AIOS."""
    print("Example 1: Code Generation")
    print("-" * 60)
    
    # Initialize
    model_selector = MultiModelSelector()
    orchestrator = TaskOrchestrator(model_selector)
    
    # Process a code generation request
    result = await orchestrator.process_request(
        "Create a Python function to calculate the Fibonacci sequence"
    )
    
    # Display results
    for step in result['steps']:
        if step.get('success') and 'code' in step:
            print(f"\nGenerated Code:\n{step['code']}")


async def example_with_tests():
    """Example: Generate code with automatic tests."""
    print("\n\nExample 2: Code Generation with Tests")
    print("-" * 60)
    
    model_selector = MultiModelSelector()
    orchestrator = TaskOrchestrator(model_selector)
    
    # This will generate code and automatically create tests
    result = await orchestrator.process_request(
        "Build a Python class for a simple calculator with add and subtract methods"
    )
    
    # Display all steps
    for i, step in enumerate(result['steps'], 1):
        print(f"\nStep {i} - {step.get('agent')}:")
        if 'code' in step:
            print(f"Code:\n{step['code'][:200]}...")
        if 'test_code' in step:
            print(f"Tests:\n{step['test_code'][:200]}...")


async def example_task_types():
    """Example: Different task types."""
    print("\n\nExample 3: Task Classification")
    print("-" * 60)
    
    from aios.utils.task_classifier import TaskClassifier
    
    classifier = TaskClassifier()
    
    test_inputs = [
        "Create a web scraper in Python",
        "Optimize this slow database query",
        "Generate unit tests for my function",
        "Deploy this app to production"
    ]
    
    for input_text in test_inputs:
        result = classifier.classify(input_text)
        print(f"\nInput: {input_text}")
        print(f"Classified as: {result['task_type']}")
        print(f"Confidence: {result['confidence']:.2f}")
        print(f"Keywords: {', '.join(result['matched_keywords'][:3])}")


async def main():
    """Run all examples."""
    print("=" * 60)
    print("AIOS Programming Examples")
    print("=" * 60)
    
    # Run examples
    await example_task_types()
    await example_code_generation()
    await example_with_tests()
    
    print("\n" + "=" * 60)
    print("Examples completed!")
    print("=" * 60)


if __name__ == "__main__":
    asyncio.run(main())
