# AutoGen Multi-Agent System

A comprehensive multi-agent framework using AutoGen for coordinated software development with specialized AI agents.

## Overview

This system provides a team of specialized AI agents that work together to complete software development tasks:

- **Project Manager** - Coordinates the team and interfaces with you
- **Frontend Developer** - Handles UI/UX development
- **Backend Developer** - Handles server logic and APIs
- **DevOps Engineer** - Handles deployment and infrastructure
- **QA Tester** - Ensures quality and testing

**You only interact with the Project Manager**, who coordinates with the team to complete your requests.

## Features

- 🤖 **Multi-Agent Coordination** - Specialized agents working together
- 💬 **Natural Language Interface** - Describe what you want in plain English
- 🔄 **Automatic Git Operations** - Auto-commit and branch management
- 🚀 **Deployment Automation** - Deploy to Vercel, Netlify, AWS, or Docker
- 📝 **Workflow Management** - Structured task breakdown and execution
- 🎯 **Role-Based Expertise** - Each agent has specialized knowledge

## Installation

### Prerequisites

- Python 3.8 or higher
- Git (for version control features)
- (Optional) OpenAI API key for GPT-4
- (Optional) Docker (for containerized deployments)

### Setup

1. **Clone or navigate to the project:**
```bash
cd autogen-multiagent
```

2. **Install dependencies:**
```bash
py -m pip install pyautogen
```

3. **Configure API keys:**

Create a `.env` file or set environment variables:

```bash
# For OpenAI GPT-4
export OPENAI_API_KEY="your-api-key-here"

# Or use local models (no API key needed)
# See configs/config.py for LOCAL_LLM_CONFIG
```

### Alternative: Use Local Models (No API Key Required)

You can use local models via Ollama or LM Studio:

1. Install Ollama: https://ollama.ai/
2. Pull a model: `ollama pull llama2`
3. Update `configs/config.py` to use `LOCAL_LLM_CONFIG`

## Quick Start

### Interactive Mode

Simply run the manager interface:

```bash
py manager_interface.py
```

Then interact with the Project Manager naturally:

```
You: Create a responsive navbar with logo, menu items, and a mobile toggle

Project Manager: [Analyzes task and coordinates team...]
Frontend Developer: [Creates the navbar code...]
QA Tester: [Reviews and tests...]
Manager: [Delivers final result...]
```

### Programmatic Usage

```python
from manager_interface import ManagerInterface

# Create the interface
interface = ManagerInterface()

# Execute a task
interface.execute_task(
    "Build a login form with email and password validation"
)
```

### With Git Integration

```python
from manager_interface import ManagerInterface

# Enable Git automation
interface = ManagerInterface(enable_git=True)

# This will execute the task AND commit changes
interface.execute_feature_development(
    feature_description="Add dark mode toggle to the application",
    auto_git=True
)
```

### With Deployment

```python
from manager_interface import ManagerInterface

# Enable both Git and deployment
interface = ManagerInterface(
    enable_git=True,
    enable_deployment=True
)

# Full workflow: develop, commit, deploy
interface.execute_feature_development(
    feature_description="Create user dashboard with analytics",
    auto_git=True,
    auto_deploy=True
)
```

## Usage Examples

### Example 1: Simple Task

```bash
py manager_interface.py "Create a button that changes color on hover"
```

### Example 2: Complex Feature

```bash
py manager_interface.py "Build a responsive contact form with validation"
```

### Example 3: Run Examples

```bash
# Basic example
py examples/example_basic.py

# Full workflow example
py examples/example_full_workflow.py
```

## Project Structure

```
autogen-multiagent/
├── agents/
│   ├── __init__.py
│   └── agent_factory.py      # Agent creation and configuration
├── configs/
│   ├── __init__.py
│   └── config.py              # System configuration
├── utils/
│   ├── __init__.py
│   ├── git_utils.py           # Git automation
│   └── deployment_utils.py    # Deployment automation
├── examples/
│   ├── example_basic.py       # Basic usage example
│   └── example_full_workflow.py  # Full workflow example
├── workflows/                  # Custom workflow definitions
├── manager_interface.py        # Main entry point
└── README.md                   # This file
```

## Configuration

Edit `configs/config.py` to customize:

### LLM Configuration

```python
LLM_CONFIG = {
    "config_list": [
        {
            "model": "gpt-4",
            "api_key": os.environ.get("OPENAI_API_KEY"),
        }
    ],
    "temperature": 0.7,
}
```

### Git Configuration

```python
GIT_CONFIG = {
    "auto_commit": True,
    "branch_strategy": "feature-branches",
}
```

### Deployment Configuration

```python
DEPLOYMENT_CONFIG = {
    "auto_deploy": False,
    "platform": "vercel",  # Options: vercel, netlify, aws, docker
    "staging_enabled": True,
}
```

## Agent Roles

### Project Manager
- Coordinates all team members
- Breaks down complex tasks
- Makes architectural decisions
- Reports progress to you

### Frontend Developer
- HTML, CSS, JavaScript expertise
- React, Vue, Angular
- Responsive design
- UI/UX best practices

### Backend Developer
- Python, Node.js expertise
- API design and development
- Database modeling
- Security best practices

### DevOps Engineer
- CI/CD pipeline setup
- Docker and containerization
- Cloud platform deployment
- Infrastructure automation

### QA Tester
- Test planning and execution
- Bug identification
- Quality assurance
- Accessibility testing

## Workflows

### Standard Development Workflow

1. You describe the task to the Manager
2. Manager breaks it into subtasks
3. Manager assigns tasks to specialists
4. Specialists complete their work
5. QA reviews and tests
6. Manager delivers the final result

### Feature Development Workflow

1. Manager coordinates feature planning
2. Frontend/Backend work in parallel
3. DevOps prepares deployment
4. QA validates functionality
5. Auto-commit to Git (if enabled)
6. Auto-deploy (if enabled)

## Advanced Usage

### Custom Workflows

Create custom workflows in `workflows/`:

```python
from agents.agent_factory import AgentFactory
from autogen import GroupChat, GroupChatManager

# Create specific team compositions
team = [
    AgentFactory.create_frontend_developer(),
    AgentFactory.create_qa_tester(),
]

# Define custom workflow logic
# ...
```

### Modify Agent Behavior

Edit `configs/config.py` to customize agent system messages and capabilities.

### Integration with Existing Projects

```python
import os
os.chdir("/path/to/your/project")

interface = ManagerInterface(enable_git=True)
interface.execute_task("Add feature X to the existing codebase")
```

## Troubleshooting

### API Key Issues

```bash
# Set your OpenAI API key
export OPENAI_API_KEY="sk-..."

# Or use local models (no key needed)
# Update configs/config.py to use LOCAL_LLM_CONFIG
```

### Git Errors

```bash
# Ensure Git is initialized
git init

# Configure Git user
git config user.name "Your Name"
git config user.email "your.email@example.com"
```

### Deployment Errors

```bash
# Verify deployment tool is installed
vercel --version  # or
netlify --version

# Login to platform
vercel login
netlify login
```

## Best Practices

1. **Be Specific** - Provide clear requirements to the Manager
2. **Use Git Branches** - Enable feature-branch strategy for complex features
3. **Test Before Deploy** - Let QA validate before deployment
4. **Review Code** - Agents provide code, but you should review it
5. **Iterate** - Refine requirements based on agent outputs

## Limitations

- Agents cannot execute arbitrary code (safety feature)
- API costs depend on usage and model choice (use local models to avoid costs)
- Complex tasks may require multiple rounds of clarification
- Deployment requires proper tool installation and authentication

## Examples Gallery

### Create a Landing Page

```python
interface.execute_task("""
Create a modern landing page with:
- Hero section with call-to-action
- Features section with 3 features
- Testimonials
- Contact form
- Mobile responsive
""")
```

### Build a REST API

```python
interface.execute_task("""
Create a REST API for a todo application with:
- CRUD operations for todos
- User authentication
- Input validation
- Error handling
- API documentation
""")
```

### Setup CI/CD Pipeline

```python
interface.execute_task("""
Set up a GitHub Actions CI/CD pipeline with:
- Automated testing
- Code linting
- Build process
- Deployment to Vercel
- Pull request previews
""")
```

## Contributing

This system is designed to be extended. You can:

- Add new agent roles
- Create custom workflows
- Integrate additional deployment platforms
- Add new automation features

## License

MIT License

## Support

For issues and questions:
1. Check the examples in `examples/`
2. Review configuration in `configs/config.py`
3. Consult the AutoGen documentation: https://microsoft.github.io/autogen/

## Credits

Built with [AutoGen](https://microsoft.github.io/autogen/) by Microsoft Research.
