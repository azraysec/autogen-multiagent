# Quick Start Guide

Get up and running with AutoGen Multi-Agent System in 5 minutes!

## Prerequisites

- Python 3.8+ installed
- (Optional) OpenAI API key OR Ollama for local models

## Installation

```bash
# Navigate to project
cd autogen-multiagent

# Run setup script
py setup.py
```

This will:
- Install dependencies
- Check your system
- Create configuration files
- Run demo (optional)

## Configuration

### Option A: Use OpenAI GPT-4 (Costs money, high quality)

```bash
# Windows
set OPENAI_API_KEY=sk-your-key-here

# Linux/Mac
export OPENAI_API_KEY=sk-your-key-here
```

### Option B: Use Local Models (Free, good quality)

1. Install Ollama from https://ollama.ai/
2. Pull a model:
   ```bash
   ollama pull llama2
   ```
3. Edit `configs/config.py`:
   ```python
   # Change LLM_CONFIG to LOCAL_LLM_CONFIG in manager_interface.py
   # Or update the imports
   ```

## Usage

### 1. Interactive Mode (Recommended for first time)

```bash
py manager_interface.py
```

Then type your requests:
```
You: Create a button that says "Click me" and changes color on hover
```

### 2. Command Line

```bash
py manager_interface.py "Create a responsive navbar with logo and menu"
```

### 3. Run Examples

```bash
# View system demo (no API key needed)
py examples/example_demo.py

# Basic task example (requires API key)
py examples/example_basic.py

# Full workflow example (requires API key)
py examples/example_full_workflow.py
```

## First Task Examples

Try these simple tasks to get started:

```bash
# Simple UI element
py manager_interface.py "Create a card component with title, description, and button"

# Form with validation
py manager_interface.py "Build a signup form with email, password, and validation"

# Interactive feature
py manager_interface.py "Create a todo list where users can add and remove items"
```

## Interactive Session Example

```
$ py manager_interface.py

================================================================================
AutoGen Multi-Agent System - Manager Interface
================================================================================

You are chatting with the Project Manager.
The Manager will coordinate with the team to complete your requests.

Commands:
  - Type your request and press Enter
  - Type 'exit' or 'quit' to end the session
  - Type 'help' for more information

================================================================================

You: Create a simple calculator with +, -, *, / operations

[Manager analyzes and delegates...]
[Frontend Dev creates HTML/CSS/JS...]
[QA tests functionality...]
[Manager delivers result...]

You: Add a clear button and history of calculations

[Team iterates on previous work...]

You: exit

Thank you for using the AutoGen Multi-Agent System!
```

## What You Can Build

The system can help you with:

### Frontend Development
- UI components (buttons, forms, cards, etc.)
- Complete pages (landing pages, dashboards, etc.)
- Responsive layouts
- Interactive features
- Animations and transitions

### Backend Development
- REST APIs
- Database schemas
- Authentication systems
- Business logic
- API documentation

### DevOps & Deployment
- CI/CD pipelines
- Docker configurations
- Deployment scripts
- Infrastructure setup
- Monitoring and logging

### Quality Assurance
- Test plans
- Test cases
- Bug reports
- Code reviews
- Accessibility checks

## Tips for Best Results

1. **Be Specific**: Instead of "make a form", say "create a contact form with name, email, message fields and validation"

2. **Break Down Large Tasks**: Instead of "build an e-commerce site", break it into "create product listing", "add shopping cart", etc.

3. **Iterate**: Start simple, then add features incrementally

4. **Review Output**: Agents provide code and suggestions - always review before using

5. **Use Git Integration**: Enable `enable_git=True` to automatically commit changes

## Common Issues

### "API key not found"
```bash
# Set your API key
export OPENAI_API_KEY='your-key'

# Or use local models (free)
# Install Ollama and update config.py
```

### "Module not found"
```bash
# Install dependencies
py -m pip install -r requirements.txt
```

### "Git error"
```bash
# Configure Git
git config user.name "Your Name"
git config user.email "your@email.com"
```

## Next Steps

1. **Read the Docs**:
   - [README.md](README.md) - Full documentation
   - [USAGE.md](USAGE.md) - Detailed usage guide with examples

2. **Try Examples**:
   - Explore `examples/` directory
   - Modify examples for your needs

3. **Customize**:
   - Edit `configs/config.py` for custom settings
   - Modify agent behaviors
   - Create custom workflows

4. **Integrate**:
   - Use in your existing projects
   - Automate your development workflow
   - Build faster with AI assistance

## Support

- Check the `examples/` directory for code samples
- Read `USAGE.md` for detailed guide
- Review `configs/config.py` for configuration options
- See AutoGen docs: https://microsoft.github.io/autogen/

---

**Ready to build something amazing? Start with:**
```bash
py manager_interface.py
```

Then describe what you want to create!
