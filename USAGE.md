# Usage Guide - AutoGen Multi-Agent System

This guide provides practical examples and best practices for using the AutoGen Multi-Agent System.

## Table of Contents

1. [Getting Started](#getting-started)
2. [Basic Usage](#basic-usage)
3. [Advanced Workflows](#advanced-workflows)
4. [Real-World Examples](#real-world-examples)
5. [Best Practices](#best-practices)
6. [Troubleshooting](#troubleshooting)

## Getting Started

### First Time Setup

1. **Install dependencies:**
```bash
py -m pip install -r requirements.txt
```

2. **Configure API key (choose one):**

**Option A: OpenAI GPT-4**
```bash
# Windows
set OPENAI_API_KEY=your-key-here

# Linux/Mac
export OPENAI_API_KEY=your-key-here
```

**Option B: Local Models (Recommended - No cost)**
```bash
# Install Ollama
# Visit https://ollama.ai and download

# Pull a model
ollama pull llama2

# Update configs/config.py to use LOCAL_LLM_CONFIG instead of LLM_CONFIG
```

3. **Test the system:**
```bash
py examples/example_demo.py
```

## Basic Usage

### Interactive Chat

The simplest way to use the system:

```bash
py manager_interface.py
```

Then type your requests:

```
You: Create a responsive navbar with logo and menu items

[System processes request through the team...]

You: Add a dark mode toggle to it

[System iterates on the previous work...]

You: exit
```

### Single Command Execution

Execute a task from the command line:

```bash
py manager_interface.py "Create a contact form with email validation"
```

### Programmatic Usage

```python
from manager_interface import ManagerInterface

# Create interface
interface = ManagerInterface()

# Execute task
interface.execute_task("Build a login page with authentication")
```

## Advanced Workflows

### Feature Development with Git

```python
from manager_interface import ManagerInterface

# Enable Git integration
interface = ManagerInterface(enable_git=True)

# Develop feature with auto-commit
interface.execute_feature_development(
    feature_description="""
    Add user profile page with:
    - Avatar upload
    - Bio editing
    - Settings management
    """,
    auto_git=True,
    auto_deploy=False
)
```

This will:
1. Execute the task through the team
2. Create a feature branch (if configured)
3. Commit all changes with proper message
4. Keep your git history clean

### Full CI/CD Workflow

```python
from manager_interface import ManagerInterface

# Enable both Git and deployment
interface = ManagerInterface(
    enable_git=True,
    enable_deployment=True  # Requires deployment tools installed
)

# Complete workflow: develop → commit → deploy
interface.execute_feature_development(
    feature_description="Add real-time chat functionality",
    auto_git=True,
    auto_deploy=True  # Will deploy to configured platform
)
```

### Custom Agent Teams

For specialized tasks, create custom team compositions:

```python
from agents.agent_factory import AgentFactory
from autogen import GroupChat, GroupChatManager
from configs.config import LLM_CONFIG

# Create specific agents
frontend = AgentFactory.create_frontend_developer()
qa = AgentFactory.create_qa_tester()
user_proxy = AgentFactory.create_user_proxy()

# Create focused team
chat = GroupChat(
    agents=[frontend, qa, user_proxy],
    messages=[],
    max_round=20
)

manager = GroupChatManager(groupchat=chat, llm_config=LLM_CONFIG)

# Execute focused task
user_proxy.initiate_chat(
    manager,
    message="Create a responsive image gallery with lightbox"
)
```

## Real-World Examples

### Example 1: Build a Landing Page

```python
from manager_interface import ManagerInterface

interface = ManagerInterface()

task = """
Create a modern landing page for a SaaS product with:

HEADER:
- Logo
- Navigation menu (Features, Pricing, About, Contact)
- Sign Up button

HERO SECTION:
- Compelling headline
- Subheadline
- CTA button
- Hero image/illustration

FEATURES SECTION:
- 3 key features with icons
- Feature descriptions

PRICING SECTION:
- 3 pricing tiers
- Feature comparison

FOOTER:
- Links
- Social media icons
- Copyright

REQUIREMENTS:
- Modern, professional design
- Mobile responsive
- Fast loading
- Accessibility compliant
"""

interface.execute_task(task)
```

### Example 2: Create a REST API

```python
from manager_interface import ManagerInterface

interface = ManagerInterface(enable_git=True)

task = """
Build a REST API for a blog platform:

ENDPOINTS:
- POST /api/posts - Create new post
- GET /api/posts - List all posts (with pagination)
- GET /api/posts/:id - Get single post
- PUT /api/posts/:id - Update post
- DELETE /api/posts/:id - Delete post

FEATURES:
- JWT authentication
- Input validation
- Error handling
- Rate limiting
- API documentation (Swagger/OpenAPI)

DATABASE:
- PostgreSQL or MongoDB
- Proper schema design
- Indexes for performance

TESTS:
- Unit tests for all endpoints
- Integration tests
- Test coverage > 80%
"""

interface.execute_feature_development(task, auto_git=True)
```

### Example 3: Setup Deployment Pipeline

```python
from manager_interface import ManagerInterface

interface = ManagerInterface(enable_git=True)

task = """
Set up a complete CI/CD pipeline:

GITHUB ACTIONS WORKFLOW:
1. Trigger on push to main and pull requests
2. Run linting (ESLint, Prettier)
3. Run tests (Jest, Pytest)
4. Build the application
5. Deploy to staging (on PR)
6. Deploy to production (on main)

DEPLOYMENT:
- Use Vercel for frontend
- Use Railway/Render for backend
- Environment variables management
- Database migrations
- Health checks

MONITORING:
- Setup error tracking (Sentry)
- Performance monitoring
- Uptime monitoring

DOCUMENTATION:
- Deployment procedures
- Rollback procedures
- Environment setup
"""

interface.execute_feature_development(task, auto_git=True)
```

### Example 4: Add Feature to Existing Project

```python
import os
from manager_interface import ManagerInterface

# Navigate to your project
os.chdir("/path/to/your/project")

interface = ManagerInterface(enable_git=True)

task = """
Add a notification system to the existing application:

REQUIREMENTS:
1. Toast notifications (success, error, info, warning)
2. Notification center with history
3. Real-time notifications (WebSocket)
4. Notification preferences
5. Mark as read/unread
6. Clear all notifications

INTEGRATION:
- Use existing design system
- Follow current code patterns
- Add to existing state management
- Create reusable components

TESTING:
- Add tests for new components
- Test notification triggers
- Test real-time updates
"""

interface.execute_feature_development(task, auto_git=True)
```

## Best Practices

### 1. Be Specific and Detailed

**Good:**
```python
task = """
Create a login form with:
- Email field (validated format)
- Password field (show/hide toggle, min 8 chars)
- Remember me checkbox
- Forgot password link
- Submit button with loading state
- Error messages display
- Mobile responsive
- Accessibility features
"""
```

**Bad:**
```python
task = "Make a login page"
```

### 2. Break Down Large Features

Instead of:
```python
task = "Build a complete e-commerce platform"
```

Do:
```python
tasks = [
    "Create product listing page with filters",
    "Build shopping cart functionality",
    "Implement checkout process",
    "Add payment integration",
    "Create order management system"
]

for task in tasks:
    interface.execute_feature_development(task, auto_git=True)
```

### 3. Iterate and Refine

```python
# First iteration
interface.execute_task("Create a contact form")

# Review output, then refine
interface.execute_task("""
Update the contact form to:
- Add phone number field
- Improve validation messages
- Add success animation
- Make submit button more prominent
""")
```

### 4. Leverage QA for Quality

```python
task = """
Create a user registration form.

QA Requirements:
- Test all validation rules
- Check accessibility compliance
- Verify mobile responsiveness
- Test error scenarios
- Validate security measures
"""
```

### 5. Use Git Strategically

```python
# For experimental features
interface = ManagerInterface(enable_git=True)

# Git will create feature branches automatically
interface.execute_feature_development(
    "Experiment with new UI design",
    auto_git=True
)

# Review the branch before merging
```

## Troubleshooting

### Issue: Agents not responding

**Solution:**
```python
# Check API key
import os
print(os.environ.get('OPENAI_API_KEY'))

# Or switch to local model
# Edit configs/config.py to use LOCAL_LLM_CONFIG
```

### Issue: Git errors

**Solution:**
```bash
# Initialize Git if needed
git init

# Configure Git user
git config user.name "Your Name"
git config user.email "your.email@example.com"
```

### Issue: Deployment fails

**Solution:**
```bash
# Verify deployment tool is installed
vercel --version

# Login to platform
vercel login

# Check deployment configuration
# Edit configs/config.py DEPLOYMENT_CONFIG
```

### Issue: Task incomplete or incorrect

**Solution:**
```python
# Be more specific in requirements
# Provide examples
# Break down into smaller tasks
# Iterate with feedback

interface.execute_task("""
Previous attempt had issues with X.

Please recreate with these specific requirements:
- Requirement 1 (example: ...)
- Requirement 2 (example: ...)
- Fix issue X by doing Y
""")
```

## Tips and Tricks

### 1. Template Tasks

Save common tasks:

```python
TEMPLATES = {
    "react_component": """
    Create a React component named {name} with:
    - Props: {props}
    - State: {state}
    - Styling with Tailwind CSS
    - PropTypes validation
    - Unit tests
    """,

    "api_endpoint": """
    Create a {method} endpoint at {path}:
    - Request validation
    - Error handling
    - Response formatting
    - Unit tests
    - API documentation
    """
}

# Use template
task = TEMPLATES["react_component"].format(
    name="UserCard",
    props="user, onClick",
    state="isExpanded"
)

interface.execute_task(task)
```

### 2. Context-Aware Requests

```python
task = """
Based on the existing codebase structure:
- Follow the current component patterns
- Use the same styling approach
- Match the naming conventions
- Integrate with existing state management

Add a new feature: [feature description]
"""
```

### 3. Progressive Enhancement

```python
# Start simple
interface.execute_task("Create a basic todo list")

# Add features incrementally
interface.execute_task("Add local storage persistence")
interface.execute_task("Add drag-and-drop reordering")
interface.execute_task("Add categories and filtering")
```

## Next Steps

1. Start with `example_demo.py` to understand the system
2. Try `example_basic.py` for simple tasks
3. Explore `example_full_workflow.py` for complete workflows
4. Create your own custom workflows
5. Integrate into your development process

## Additional Resources

- [AutoGen Documentation](https://microsoft.github.io/autogen/)
- [README.md](README.md) - Full system documentation
- [configs/config.py](configs/config.py) - Configuration options
- [examples/](examples/) - More examples

---

Happy building with AutoGen Multi-Agent System! 🚀
