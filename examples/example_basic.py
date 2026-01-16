"""
Basic Example - Simple task execution
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from manager_interface import ManagerInterface


def example_simple_task():
    """Example: Simple task execution"""
    print("\n" + "="*80)
    print("EXAMPLE: Simple Task Execution")
    print("="*80 + "\n")

    # Create manager interface
    interface = ManagerInterface(enable_git=False, enable_deployment=False)

    # Execute a simple task
    task = "Create a simple HTML button with a click counter that increments when clicked"

    interface.execute_task(task)


if __name__ == "__main__":
    example_simple_task()
