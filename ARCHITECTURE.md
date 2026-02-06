# AIOS Architecture & Flow Diagrams

## System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        AIOS - AI Operating System                │
│                            (MVP v0.1.0)                          │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│                         User Interface Layer                     │
├─────────────────────────────────────────────────────────────────┤
│  • Interactive CLI (cli.py)                                      │
│  • Natural Language Input                                        │
│  • Status Monitoring & History                                   │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                    Task Classification Layer                     │
├─────────────────────────────────────────────────────────────────┤
│  • Task Classifier (task_classifier.py)                          │
│  • Keyword Matching & Pattern Recognition                        │
│  • Requirements Extraction                                       │
│  • Confidence Scoring                                            │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                   Orchestration Layer                            │
├─────────────────────────────────────────────────────────────────┤
│  • Task Orchestrator (task_orchestrator.py)                      │
│  • Agent Coordination & Workflow Management                      │
│  • Execution History & Status Tracking                           │
└────────────────────────┬────────────────────────────────────────┘
                         │
         ┌───────────────┼───────────────┐
         ▼               ▼               ▼
┌─────────────┐  ┌─────────────┐  ┌─────────────┐
│Code         │  │Testing      │  │Optimization │
│Generator    │  │Agent        │  │Agent        │
│Agent        │  │             │  │             │
└──────┬──────┘  └──────┬──────┘  └──────┬──────┘
       │                │                │
       └────────────────┼────────────────┘
                        ▼
┌─────────────────────────────────────────────────────────────────┐
│                    Model Integration Layer                       │
├─────────────────────────────────────────────────────────────────┤
│  • Multi-Model Selector (model_selector.py)                      │
│  • OpenAI Integration (GPT-4, GPT-3.5)                           │
│  • Anthropic Integration (Claude)                                │
│  • Dynamic Model Selection                                       │
│  • Fallback Template Generation                                  │
└─────────────────────────────────────────────────────────────────┘
```

---

## Data Flow Diagram

```
User Input: "Create a Python calculator class"
     │
     ▼
┌────────────────────┐
│ Task Classifier    │
│ - Analyze input    │
│ - Extract keywords │
│ - Identify type    │
└────────┬───────────┘
         │
         │ Classification Result:
         │ - Type: CODE_GENERATION
         │ - Language: Python
         │ - Confidence: 0.85
         ▼
┌────────────────────┐
│ Task Orchestrator  │
│ - Select agents    │
│ - Plan workflow    │
└────────┬───────────┘
         │
         │ Step 1: Code Generation
         ▼
┌────────────────────┐      ┌─────────────────┐
│ Code Generator     │─────▶│ Model Selector  │
│ - Build prompt     │      │ - Choose LLM    │
│ - Generate code    │◀─────│ - API call      │
└────────┬───────────┘      └─────────────────┘
         │
         │ Generated Code
         ▼
┌────────────────────┐
│ Task Orchestrator  │
│ - Receive code     │
│ - Trigger testing  │
└────────┬───────────┘
         │
         │ Step 2: Test Generation
         ▼
┌────────────────────┐      ┌─────────────────┐
│ Testing Agent      │─────▶│ Model Selector  │
│ - Analyze code     │      │ - Choose LLM    │
│ - Generate tests   │◀─────│ - API call      │
└────────┬───────────┘      └─────────────────┘
         │
         │ Test Code
         ▼
┌────────────────────┐
│ Result Assembly    │
│ - Format output    │
│ - Store history    │
└────────┬───────────┘
         │
         ▼
┌────────────────────┐
│ Display to User    │
│ - Generated code   │
│ - Test cases       │
│ - Status info      │
└────────────────────┘
```

---

## Agent Interaction Flow

```
┌──────────────────────────────────────────────────────────────┐
│                     Base Agent (Abstract)                     │
│  • execute(task) → result                                     │
│  • log_activity()                                             │
│  • get_status()                                               │
└──────────────────────────────────────────────────────────────┘
                              △
                              │
                              │ Inherits
             ┌────────────────┼────────────────┐
             │                │                │
             ▼                ▼                ▼
┌──────────────────┐ ┌──────────────┐ ┌──────────────────┐
│ Code Generator   │ │Testing Agent │ │Optimization Agent│
│                  │ │              │ │                  │
│ • Prompt build   │ │• Test gen    │ │• Refactoring     │
│ • Code synthesis │ │• Coverage    │ │• Suggestions     │
│ • Template gen   │ │• Framework   │ │• Performance     │
└──────────────────┘ └──────────────┘ └──────────────────┘
```

---

## Task Classification Logic

```
User Input
     │
     ▼
┌────────────────────────────────────────────┐
│ Keyword Extraction & Matching              │
│                                            │
│ Keywords Found:                            │
│ • "create", "build" → CODE_GENERATION      │
│ • "test", "unit test" → TESTING            │
│ • "optimize", "improve" → OPTIMIZATION     │
│ • "deploy", "release" → DEPLOYMENT         │
│ • "fix", "bug" → DEBUGGING                 │
│ • "document", "docs" → DOCUMENTATION       │
└────────────────────┬───────────────────────┘
                     │
                     ▼
┌────────────────────────────────────────────┐
│ Score Calculation                          │
│                                            │
│ For each task type:                        │
│   score = count of matching keywords       │
│   confidence = min(score / 3.0, 1.0)       │
└────────────────────┬───────────────────────┘
                     │
                     ▼
┌────────────────────────────────────────────┐
│ Result                                     │
│                                            │
│ {                                          │
│   "task_type": TaskType.CODE_GENERATION,   │
│   "confidence": 0.67,                      │
│   "matched_keywords": ["create", "build"]  │
│ }                                          │
└────────────────────────────────────────────┘
```

---

## Model Selection Strategy

```
Task Request
     │
     ▼
┌─────────────────────────────────────┐
│ Determine Task Type                 │
│ - code_generation                   │
│ - testing                           │
│ - optimization                      │
└────────────┬────────────────────────┘
             │
             ▼
┌─────────────────────────────────────┐
│ Check Available Providers           │
│                                     │
│ Priority:                           │
│ 1. User-specified provider          │
│ 2. Default provider (from config)   │
│ 3. Any available provider           │
│ 4. Fallback mode (no API)           │
└────────────┬────────────────────────┘
             │
             ▼
┌─────────────────────────────────────┐
│ Select Model Based on Task          │
│                                     │
│ Code Generation:                    │
│   Preferred: GPT-4                  │
│   Fallback: GPT-3.5-turbo           │
│                                     │
│ Testing:                            │
│   Preferred: GPT-3.5-turbo          │
│   Fallback: GPT-3.5-turbo           │
│                                     │
│ Optimization:                       │
│   Preferred: GPT-4                  │
│   Fallback: GPT-3.5-turbo           │
└────────────┬────────────────────────┘
             │
             ▼
┌─────────────────────────────────────┐
│ Execute API Call                    │
│ - Build messages                    │
│ - Set parameters                    │
│ - Handle errors                     │
│ - Return result                     │
└─────────────────────────────────────┘
```

---

## State Management

```
┌──────────────────────────────────────────┐
│         Agent Status States              │
├──────────────────────────────────────────┤
│                                          │
│  IDLE ──────────────────┐                │
│   │                     │                │
│   │ execute()           │ reset()        │
│   ▼                     │                │
│  WORKING                │                │
│   │                     │                │
│   │ success             │                │
│   ▼                     │                │
│  COMPLETED ─────────────┘                │
│   │                                      │
│   │ error                                │
│   ▼                                      │
│  ERROR ─────────────────┐                │
│                         │                │
│                         │ reset()        │
│                         ▼                │
│                        IDLE              │
│                                          │
└──────────────────────────────────────────┘
```

---

## CLI Command Flow

```
User Types Command
       │
       ▼
┌────────────────┐
│ Parse Input    │
└───────┬────────┘
        │
        ├─── "help" ────────────▶ Display Help
        │
        ├─── "status" ──────────▶ Show Agent Status
        │
        ├─── "history" ─────────▶ Show History
        │
        ├─── "clear" ───────────▶ Clear Screen
        │
        ├─── "exit" ────────────▶ Exit Program
        │
        └─── Natural Language ──▶ Process Task
                                        │
                                        ▼
                                  Task Orchestrator
                                        │
                                        ▼
                                  Display Results
```

---

## Workflow Examples

### Example 1: Simple Code Generation

```
"Create a Python function to reverse a string"
    │
    ▼
Classifier → CODE_GENERATION
    │
    ▼
Orchestrator → Code Generator Agent
    │                    │
    │                    ▼
    │              Generate Code
    │                    │
    ▼                    ▼
Return: {
    "code": "def reverse_string(s): ...",
    "language": "python"
}
```

### Example 2: Code + Tests Workflow

```
"Build a calculator class"
    │
    ▼
Classifier → CODE_GENERATION
    │
    ▼
Orchestrator
    │
    ├─ Step 1 → Code Generator
    │              │
    │              ▼
    │         Calculator Class Code
    │              │
    └─ Step 2 → Testing Agent
                   │
                   ▼
              Test Suite Code
                   │
                   ▼
Return: {
    "steps": [
        {"agent": "CodeGenerator", "code": "..."},
        {"agent": "TestingAgent", "test_code": "..."}
    ]
}
```

---

## Extension Points

```
┌────────────────────────────────────────────┐
│         How to Extend AIOS                 │
├────────────────────────────────────────────┤
│                                            │
│ 1. Add New Agent                           │
│    • Inherit from BaseAgent                │
│    • Implement execute()                   │
│    • Register in orchestrator              │
│                                            │
│ 2. Add New Task Type                       │
│    • Add to TaskType enum                  │
│    • Add keywords to classifier            │
│    • Add handler in orchestrator           │
│                                            │
│ 3. Add New LLM Provider                    │
│    • Add to ModelProvider enum             │
│    • Implement _generate_xxx() method      │
│    • Add API key handling                  │
│                                            │
│ 4. Add New Interface                       │
│    • Create new interface module           │
│    • Use TaskOrchestrator API              │
│    • Handle async operations               │
│                                            │
└────────────────────────────────────────────┘
```

---

## Performance Considerations

```
┌─────────────────────────────────────────┐
│        Optimization Points              │
├─────────────────────────────────────────┤
│                                         │
│ • Async Operations                      │
│   All agent operations are async        │
│   Allows concurrent processing          │
│                                         │
│ • Caching (Future)                      │
│   Cache common prompts                  │
│   Store successful patterns             │
│                                         │
│ • Model Selection                       │
│   Use cheaper models when possible      │
│   Fallback to templates offline         │
│                                         │
│ • Parallel Execution (Future)           │
│   Run independent agents in parallel    │
│   Batch similar requests                │
│                                         │
└─────────────────────────────────────────┘
```

---

## Security Layers

```
┌─────────────────────────────────────────┐
│        Security Considerations          │
├─────────────────────────────────────────┤
│                                         │
│ • API Key Management                    │
│   Environment variables only            │
│   Never logged or exposed               │
│                                         │
│ • Input Validation                      │
│   Sanitize user inputs                  │
│   Prevent injection attacks             │
│                                         │
│ • Output Validation (Future)            │
│   Verify generated code                 │
│   Scan for vulnerabilities              │
│                                         │
│ • Rate Limiting (Future)                │
│   Prevent API abuse                     │
│   Respect provider limits               │
│                                         │
└─────────────────────────────────────────┘
```

---

This architecture diagram provides a comprehensive view of how AIOS components interact and process user requests through the multi-agent system.
