"""
Demo Example - Shows the system structure without requiring API keys
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from agents.agent_factory import AgentFactory
from configs.config import AGENT_CONFIGS


def demo_system_overview():
    """
    Demonstrate the system structure and agent roles
    """
    print("\n" + "="*80)
    print("AutoGen Multi-Agent System - Demo Overview")
    print("="*80 + "\n")

    print("SYSTEM ARCHITECTURE")
    print("-" * 80)
    print("""
    User Input
        |
        v
    Project Manager (Orchestrator)
        |
        v
    +----------+----------+----------+----------+
    |          |          |          |          |
    Frontend   Backend    DevOps     QA
    Developer  Developer  Engineer   Tester
    |          |          |          |          |
    +----------+----------+----------+----------+
        |
        v
    Coordinated Result
        |
        v
    Back to User
    """)

    print("\nAGENT ROLES AND CAPABILITIES")
    print("-" * 80)

    for role, config in AGENT_CONFIGS.items():
        print(f"\n{role.upper()}: {config['name']}")
        print(f"Role: {config['system_message'][:200]}...")
        print()

    print("\nEXAMPLE WORKFLOW")
    print("-" * 80)
    print("""
1. USER REQUEST:
   "Create a responsive login page with email and password fields"

2. PROJECT MANAGER analyzes and breaks down:
   - UI Design requirements
   - Form validation logic
   - Responsive layout needs
   - Security considerations
   - Testing requirements

3. FRONTEND DEVELOPER:
   - Creates HTML structure
   - Designs CSS with responsive breakpoints
   - Implements client-side validation
   - Adds accessibility features

4. BACKEND DEVELOPER:
   - Reviews authentication requirements
   - Suggests API endpoints needed
   - Proposes security measures (HTTPS, CSRF tokens)

5. DEVOPS ENGINEER:
   - Recommends deployment approach
   - Suggests CI/CD integration
   - Proposes environment configuration

6. QA TESTER:
   - Creates test cases
   - Checks different screen sizes
   - Validates form behavior
   - Tests accessibility

7. PROJECT MANAGER:
   - Integrates all feedback
   - Ensures requirements met
   - Delivers final solution to user
    """)

    print("\nHOW TO USE")
    print("-" * 80)
    print("""
OPTION 1: Interactive Mode
    py manager_interface.py

    Then type your requests naturally:
    > Create a button that changes color on hover
    > Build a REST API for user registration
    > Set up automated testing

OPTION 2: Command Line
    py manager_interface.py "Your task description here"

OPTION 3: Programmatic
    from manager_interface import ManagerInterface

    interface = ManagerInterface()
    interface.execute_task("Your task here")

OPTION 4: Full Workflow (with Git and Deployment)
    interface = ManagerInterface(enable_git=True, enable_deployment=True)
    interface.execute_feature_development("Feature description", auto_git=True, auto_deploy=True)
    """)

    print("\nCONFIGURATION NEEDED")
    print("-" * 80)
    print("""
Before running with real agents, you need:

1. OpenAI API Key (for GPT-4):
   export OPENAI_API_KEY="your-key-here"

   OR use LOCAL models (no API key needed):
   - Install Ollama: https://ollama.ai/
   - Run: ollama pull llama2
   - Update configs/config.py to use LOCAL_LLM_CONFIG

2. Git Configuration (for auto-commit):
   git config user.name "Your Name"
   git config user.email "your.email@example.com"

3. Deployment Tools (optional):
   - Vercel: npm install -g vercel && vercel login
   - Netlify: npm install -g netlify-cli && netlify login
   - Docker: Install Docker Desktop
    """)

    print("\nNEXT STEPS")
    print("-" * 80)
    print("""
1. Set up your API key or local model
2. Run: py manager_interface.py
3. Start with a simple task
4. Explore the examples/ directory
5. Read the full README.md
    """)

    print("\n" + "="*80)
    print("Demo completed! Ready to get started?")
    print("="*80 + "\n")


if __name__ == "__main__":
    demo_system_overview()
