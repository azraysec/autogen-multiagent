"""
Manager Interface - Main entry point for user interaction
User only interacts with the Manager, who coordinates the team
"""

from autogen import GroupChat, GroupChatManager
from agents.agent_factory import AgentFactory
from configs.config import LLM_CONFIG, WORKFLOW_CONFIG
from utils.git_utils import GitManager
from utils.deployment_utils import DeploymentManager
import sys


class ManagerInterface:
    """Interface for user to interact with the Manager agent"""

    def __init__(self, llm_config=None, enable_git=True, enable_deployment=False):
        """
        Initialize the Manager Interface

        Args:
            llm_config: LLM configuration (defaults to config.py settings)
            enable_git: Enable automatic git operations
            enable_deployment: Enable automatic deployments
        """
        self.llm_config = llm_config or LLM_CONFIG
        self.agents = AgentFactory.create_all_agents(self.llm_config)

        # Initialize utilities
        self.git_manager = GitManager() if enable_git else None
        self.deployment_manager = DeploymentManager() if enable_deployment else None

        # Create group chat with all agents
        self.group_chat = GroupChat(
            agents=[
                self.agents["manager"],
                self.agents["frontend"],
                self.agents["backend"],
                self.agents["devops"],
                self.agents["qa"],
                self.agents["user_proxy"],
            ],
            messages=[],
            max_round=WORKFLOW_CONFIG["max_rounds"],
            speaker_selection_method=WORKFLOW_CONFIG["speaker_selection_method"],
        )

        # Create group chat manager
        self.chat_manager = GroupChatManager(
            groupchat=self.group_chat,
            llm_config=self.llm_config,
        )

    def execute_task(self, task_description: str):
        """
        Execute a task by delegating to the Manager

        Args:
            task_description: Description of the task from the user

        Returns:
            Chat history and results
        """
        print(f"\n{'='*80}")
        print(f"TASK: {task_description}")
        print(f"{'='*80}\n")

        # Start the conversation with the Manager
        self.agents["user_proxy"].initiate_chat(
            self.chat_manager,
            message=f"""Hello Team,

I have a new task from the user:

{task_description}

As the Project Manager, please:
1. Analyze the requirements
2. Break down the task into actionable items
3. Assign work to the appropriate team members
4. Coordinate the implementation
5. Ensure quality through QA
6. Report back with the final result

Let's get started!""",
        )

        return self.group_chat.messages

    def execute_feature_development(self, feature_description: str, auto_git=True, auto_deploy=False):
        """
        Complete feature development workflow with git and deployment

        Args:
            feature_description: Description of the feature
            auto_git: Automatically commit changes
            auto_deploy: Automatically deploy after completion

        Returns:
            Task result
        """
        print(f"\n{'='*80}")
        print(f"FEATURE DEVELOPMENT WORKFLOW")
        print(f"{'='*80}\n")

        # Execute the task
        messages = self.execute_task(feature_description)

        # Git operations
        if auto_git and self.git_manager:
            print("\n[Git] Committing changes...")
            self.git_manager.auto_commit(feature_description)

        # Deployment
        if auto_deploy and self.deployment_manager:
            print("\n[Deployment] Deploying to production...")
            self.deployment_manager.deploy()

        return messages

    def chat_interactive(self):
        """
        Interactive chat mode where user can continuously interact with the Manager
        """
        print("\n" + "="*80)
        print("AutoGen Multi-Agent System - Manager Interface")
        print("="*80)
        print("\nYou are chatting with the Project Manager.")
        print("The Manager will coordinate with the team to complete your requests.")
        print("\nCommands:")
        print("  - Type your request and press Enter")
        print("  - Type 'exit' or 'quit' to end the session")
        print("  - Type 'help' for more information")
        print("\n" + "="*80 + "\n")

        while True:
            try:
                user_input = input("You: ").strip()

                if not user_input:
                    continue

                if user_input.lower() in ["exit", "quit", "q"]:
                    print("\nThank you for using the AutoGen Multi-Agent System!")
                    break

                if user_input.lower() == "help":
                    self.show_help()
                    continue

                # Execute the task
                self.execute_task(user_input)

            except KeyboardInterrupt:
                print("\n\nSession interrupted. Goodbye!")
                break
            except Exception as e:
                print(f"\n[ERROR] {str(e)}")
                print("Please try again or type 'exit' to quit.\n")

    def show_help(self):
        """Show help information"""
        print("\n" + "="*80)
        print("HELP - AutoGen Multi-Agent System")
        print("="*80)
        print("""
This system consists of a team of specialized AI agents:

1. Project Manager (Manager/Orchestrator)
   - Coordinates all team members
   - Breaks down tasks
   - Makes final decisions

2. Frontend Developer
   - Handles UI/UX development
   - HTML, CSS, JavaScript, React, Vue, etc.

3. Backend Developer
   - Handles server logic and APIs
   - Python, Node.js, databases, etc.

4. DevOps Engineer
   - Handles deployment and infrastructure
   - CI/CD, Docker, cloud platforms

5. QA Tester
   - Ensures quality and finds bugs
   - Testing and quality assurance

HOW TO USE:
- Simply describe what you want to build or accomplish
- The Manager will coordinate the team to complete it
- You'll see the team discussion and final results

EXAMPLES:
- "Create a responsive login page with email and password"
- "Build a REST API for user authentication"
- "Set up a CI/CD pipeline for automated deployment"
- "Add a dark mode toggle to our website"

The team will work together to complete your request!
""")
        print("="*80 + "\n")


def main():
    """Main entry point"""
    # Check for command line arguments
    if len(sys.argv) > 1:
        task = " ".join(sys.argv[1:])
        interface = ManagerInterface()
        interface.execute_task(task)
    else:
        # Interactive mode
        interface = ManagerInterface()
        interface.chat_interactive()


if __name__ == "__main__":
    main()
