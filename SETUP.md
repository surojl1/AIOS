# AIOS - AI Operating System 🤖

An AI-driven operating system that uses intelligent agents to automate software development tasks including code generation, testing, and optimization.

## 🌟 Features

- **Multi-Agent Architecture**: Specialized AI agents for different tasks
  - Code Generator Agent: Generates code from natural language
  - Testing Agent: Creates comprehensive unit tests
  - Optimization Agent: Refactors and optimizes code
  
- **Task Orchestration**: Intelligent coordination between agents
- **Multi-Model Support**: Integrates with OpenAI and Anthropic APIs
- **Interactive CLI**: User-friendly command-line interface
- **Extensible Design**: Easy to add new agents and capabilities

## 📋 Prerequisites

- Python 3.8 or higher
- (Optional) OpenAI API key for AI-powered features
- (Optional) Anthropic API key for Claude integration

## 🚀 Quick Start

### 1. Clone the Repository

```bash
git clone <repository-url>
cd AIOS
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure API Keys (Optional)

Create a `.env` file from the example:

```bash
cp .env.example .env
```

Edit `.env` and add your API keys:

```
OPENAI_API_KEY=your_openai_api_key_here
ANTHROPIC_API_KEY=your_anthropic_api_key_here
```

**Note**: AIOS works in fallback mode without API keys, but AI-powered features require at least one provider configured.

### 4. Run AIOS

```bash
python main.py
```

## 💻 Usage

Once AIOS is running, you can interact with it using natural language commands:

### Code Generation
```
AIOS> Create a Python function to calculate factorial
AIOS> Build a web scraper for extracting article titles
AIOS> Generate a REST API endpoint for user authentication
```

### Testing
```
AIOS> Generate unit tests for my calculator function
AIOS> Create test cases for the user validation module
```

### Optimization
```
AIOS> Optimize this code for better performance
AIOS> Refactor my function to improve readability
```

### Special Commands
- `help` - Show available commands
- `status` - Show agent status
- `history` - Show execution history
- `clear` - Clear the screen
- `exit` or `quit` - Exit AIOS

## 🏗️ Architecture

```
AIOS/
├── aios/
│   ├── agents/           # AI agent implementations
│   │   ├── base_agent.py
│   │   ├── code_generator.py
│   │   ├── testing_agent.py
│   │   └── optimization_agent.py
│   ├── orchestrator/     # Task coordination
│   │   └── task_orchestrator.py
│   ├── models/           # LLM integration
│   │   └── model_selector.py
│   ├── interface/        # User interfaces
│   │   └── cli.py
│   └── utils/           # Utilities
│       └── task_classifier.py
└── main.py              # Entry point
```

## 🔧 Configuration

### Environment Variables

- `OPENAI_API_KEY`: Your OpenAI API key
- `ANTHROPIC_API_KEY`: Your Anthropic API key
- `AIOS_DEFAULT_PROVIDER`: Default LLM provider (openai/anthropic)
- `AIOS_LOG_LEVEL`: Logging level (DEBUG/INFO/WARNING/ERROR)

## 🧪 Development

### Running Tests

```bash
pytest
```

### Adding New Agents

1. Create a new agent class inheriting from `BaseAgent`
2. Implement the `execute()` method
3. Register the agent in the orchestrator
4. Add task type to the classifier

Example:

```python
from aios.agents.base_agent import BaseAgent, AgentStatus

class MyCustomAgent(BaseAgent):
    def __init__(self, model_selector=None):
        super().__init__("MyCustomAgent", model_selector)
    
    async def execute(self, task):
        # Implementation here
        pass
```

## 🎯 Roadmap

### MVP (Current)
- ✅ Basic agent framework
- ✅ Code generation
- ✅ Test generation
- ✅ Code optimization
- ✅ CLI interface
- ✅ Multi-model support

### Future Enhancements
- [ ] Deployment agent
- [ ] Debugging agent
- [ ] Documentation generator
- [ ] Web interface
- [ ] Version control integration
- [ ] CI/CD pipeline automation
- [ ] Knowledge base with learning
- [ ] Real-time monitoring dashboard

## 🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues.

## 📄 License

See [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

Built with the vision of making software development more accessible through AI automation.

---

**Note**: This is an MVP (Minimum Viable Product) version. Some features mentioned in the conceptual design are planned for future releases.
