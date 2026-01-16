"""
Full Workflow Example - Complete feature development with Git and deployment
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from manager_interface import ManagerInterface


def example_full_feature_development():
    """Example: Complete feature development workflow"""
    print("\n" + "="*80)
    print("EXAMPLE: Full Feature Development Workflow")
    print("="*80 + "\n")

    # Create manager interface with Git and deployment enabled
    interface = ManagerInterface(
        enable_git=True,
        enable_deployment=False  # Set to True to auto-deploy
    )

    # Execute a feature development task
    feature = """
    Create a responsive contact form with the following fields:
    - Name (required)
    - Email (required, with validation)
    - Message (required, textarea)
    - Submit button

    Requirements:
    - Use modern CSS with a professional design
    - Add client-side validation
    - Show success/error messages
    - Make it mobile-responsive
    """

    # This will:
    # 1. Execute the task through the team
    # 2. Automatically commit changes to git
    # 3. Optionally deploy (if enabled)
    interface.execute_feature_development(
        feature,
        auto_git=True,
        auto_deploy=False
    )


if __name__ == "__main__":
    example_full_feature_development()
