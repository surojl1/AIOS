# AIOS Quick Start Guide

## Overview
AIOS (AI Operating System) is an MVP implementation that demonstrates how AI agents can work together to automate software development tasks.

## Project Structure
```
AIOS/
├── aios/                    # Main package
│   ├── agents/             # AI Agent implementations
│   │   ├── base_agent.py
│   │   ├── code_generator.py
│   │   ├── testing_agent.py
│   │   └── optimization_agent.py
│   ├── orchestrator/       # Task coordination
│   │   └── task_orchestrator.py
│   ├── models/             # LLM integration
│   │   └── model_selector.py
│   ├── interface/          # User interfaces
│   │   └── cli.py
│   └── utils/              # Utility modules
│       └── task_classifier.py
├── tests/                  # Test suite
│   └── test_aios.py
├── demo.py                 # Interactive demo
├── examples.py             # Code examples
├── main.py                 # CLI entry point
├── requirements.txt        # Dependencies
├── .env.example           # Configuration template
└── SETUP.md               # Detailed setup guide
```

## Installation

### 1. Basic Setup (No API Keys Required)
```bash
# Clone and navigate to project
cd AIOS

# Install dependencies
pip install -r requirements.txt

# Run the demo
python demo.py

# Start interactive CLI
python main.py
```

### 2. With LLM Integration (Optional)
```bash
# Copy environment template
cp .env.example .env

# Edit .env and add your API key:
# OPENAI_API_KEY=sk-...
# or
# ANTHROPIC_API_KEY=sk-ant-...

# Run with AI-powered features
python main.py
```

## Usage Examples

### CLI Mode
```bash
python main.py
```

Then interact naturally:
```
AIOS> Create a Python function to sort a list
AIOS> Generate tests for my calculator
AIOS> Optimize this database query
```

### Programmatic Mode
```python
import asyncio
from aios.orchestrator.task_orchestrator import TaskOrchestrator

async def main():
    orchestrator = TaskOrchestrator()
    result = await orchestrator.process_request(
        "Create a Python web scraper"
    )
    print(result)

asyncio.run(main())
```

## Features

### Current MVP Features
- ✅ **Task Classification**: Identifies task types from natural language
- ✅ **Code Generation**: Creates code in multiple languages
- ✅ **Test Generation**: Automatically generates unit tests
- ✅ **Code Optimization**: Provides improvement suggestions
- ✅ **Multi-Agent System**: Coordinates specialized agents
- ✅ **Fallback Mode**: Works without API keys

### Supported Task Types
1. **Code Generation**: Create functions, classes, modules
2. **Testing**: Generate unit tests and test cases
3. **Optimization**: Refactor and improve code
4. **Debugging**: (Planned)
5. **Deployment**: (Planned)
6. **Documentation**: (Planned)

### Supported Languages
- Python
- JavaScript/TypeScript
- Java
- C++
- Go
- Rust
- And more...

## Commands

### CLI Commands
- `help` - Show available commands
- `status` - Check agent status
- `history` - View execution history
- `clear` - Clear screen
- `exit` / `quit` - Exit AIOS

## Testing

Run the test suite:
```bash
pytest tests/test_aios.py -v
```

Run with coverage:
```bash
pytest tests/ --cov=aios --cov-report=html
```

## Configuration

Environment variables in `.env`:
```bash
# Required for AI features (choose one or both)
OPENAI_API_KEY=your_key_here
ANTHROPIC_API_KEY=your_key_here

# Optional settings
AIOS_DEFAULT_PROVIDER=openai    # or anthropic
AIOS_LOG_LEVEL=INFO             # DEBUG, INFO, WARNING, ERROR
```

## Troubleshooting

### No LLM configured
**Problem**: "Using fallback mode - no LLM available"
**Solution**: Set `OPENAI_API_KEY` or `ANTHROPIC_API_KEY` in `.env`

### Import errors
**Problem**: ModuleNotFoundError
**Solution**: `pip install -r requirements.txt`

### Async errors
**Problem**: Event loop issues
**Solution**: Use Python 3.8+ and ensure asyncio is installed

## Next Steps

1. **Try the demo**: `python demo.py`
2. **Run examples**: `python examples.py`
3. **Start CLI**: `python main.py`
4. **Run tests**: `pytest tests/`
5. **Configure LLMs**: Add API keys to `.env`

## Architecture Overview

```
User Input
    ↓
Task Classifier (identifies task type)
    ↓
Task Orchestrator (coordinates agents)
    ↓
[Code Generator] → [Testing Agent] → [Optimization Agent]
    ↓
Multi-Model Selector (chooses best LLM)
    ↓
Result Output
```

## Development

### Adding a New Agent
```python
from aios.agents.base_agent import BaseAgent, AgentStatus

class MyAgent(BaseAgent):
    def __init__(self, model_selector=None):
        super().__init__("MyAgent", model_selector)
    
    async def execute(self, task):
        self.status = AgentStatus.WORKING
        # Implementation
        return {"success": True, "result": "..."}
```

### Extending Task Types
Edit `aios/utils/task_classifier.py`:
```python
class TaskType(Enum):
    MY_NEW_TASK = "my_new_task"
```

## Resources

- Full Setup: See [SETUP.md](SETUP.md)
- Conceptual Design: See [README.md](README.md)
- Examples: See [examples.py](examples.py)
- Tests: See [tests/test_aios.py](tests/test_aios.py)

## Support

For issues or questions:
1. Check SETUP.md for detailed documentation
2. Review examples.py for usage patterns
3. Run demo.py to verify installation
4. Check test results for system health

## License

See LICENSE file for details.
