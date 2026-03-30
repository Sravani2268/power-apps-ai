# Power Apps AI Agent Design Document

## Objective
Create a CLI-based AI agent to assist Power Apps developers with day-to-day tasks like generating/explaining formulas, fixing errors, and advising on best practices.

## Core Features
1. **Formula Generation**: Convert natural language descriptions into valid Power Fx formulas.
2. **Formula Explanation**: Break down complex Power Fx formulas into understandable steps.
3. **Error Troubleshooting**: Provide potential fixes for common Power Apps errors or error messages.
4. **Best Practices Guidance**: Suggest app architecture, performance optimizations, and responsiveness patterns.

## Tech Stack
- **Language**: Python 3.9+
- **LLM API**: Google's Gemini (using `google-generativeai`)
- **CLI Framework**: `click` for a robust command-line interface.
- **Environment Management**: `python-dotenv` for managing API keys.
- **Testing**: `pytest`.

## Project Structure
```text
power_apps_agent/
├── __init__.py
├── main.py          # CLI entry point
├── engine.py        # Core logic for interfacing with Gemini
├── prompts.py       # Task-specific system prompts
├── utils.py         # Helper functions
└── commands/        # CLI command implementations
    ├── __init__.py
    ├── formula.py   # generate/explain commands
    ├── error.py     # troubleshoot command
    └── advice.py    # best-practices command
tests/               # Unit and integration tests
requirements.txt     # Dependency list
.env.example         # Template for environment variables
README.md            # User documentation
```

## Implementation Strategy
1. **Setup**: Initialize the project structure and install dependencies.
2. **LLM Integration**: Implement the `engine.py` to handle calls to Gemini.
3. **Prompt Engineering**: Develop robust system prompts for each task in `prompts.py`.
4. **CLI Development**: Build the command structure using `click`.
5. **Testing**: Add unit tests for each command and integration tests for the LLM flow.
6. **Documentation**: Provide clear instructions on how to use the agent.

## Visuals (Aesthetics)
While it's a CLI, we'll use:
- **Rich Formatting**: Use the `rich` library for colorful, well-structured output (tables, bold text, syntax highlighting for Power Fx).
- **Interactive Prompts**: Use `questionary` or `click` for a smooth interactive experience.

---
**Approved by user?** (Yes/No)
