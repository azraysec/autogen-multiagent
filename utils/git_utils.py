"""
Git Utilities - Automate git operations
"""

import subprocess
import os
from datetime import datetime
from configs.config import GIT_CONFIG


class GitManager:
    """Manages Git operations for the multi-agent system"""

    def __init__(self, repo_path="."):
        """
        Initialize Git Manager

        Args:
            repo_path: Path to the git repository
        """
        self.repo_path = repo_path
        self.config = GIT_CONFIG

    def run_git_command(self, command):
        """
        Run a git command

        Args:
            command: Git command as a list

        Returns:
            Command output
        """
        try:
            result = subprocess.run(
                command,
                cwd=self.repo_path,
                capture_output=True,
                text=True,
                check=True
            )
            return result.stdout.strip()
        except subprocess.CalledProcessError as e:
            print(f"[Git Error] {e.stderr}")
            return None

    def is_git_repo(self):
        """Check if the current directory is a git repository"""
        return os.path.exists(os.path.join(self.repo_path, ".git"))

    def init_repo(self):
        """Initialize a new git repository"""
        if not self.is_git_repo():
            print("[Git] Initializing new repository...")
            return self.run_git_command(["git", "init"])
        return None

    def get_status(self):
        """Get git status"""
        return self.run_git_command(["git", "status", "--short"])

    def has_changes(self):
        """Check if there are uncommitted changes"""
        status = self.get_status()
        return status is not None and len(status) > 0

    def add_all(self):
        """Stage all changes"""
        return self.run_git_command(["git", "add", "."])

    def commit(self, message):
        """
        Create a commit

        Args:
            message: Commit message

        Returns:
            Commit output
        """
        # Format commit message with co-author
        full_message = self.config["commit_message_template"].format(
            task_description=message
        )

        return self.run_git_command(["git", "commit", "-m", full_message])

    def create_branch(self, branch_name):
        """
        Create and checkout a new branch

        Args:
            branch_name: Name of the branch

        Returns:
            Command output
        """
        return self.run_git_command(["git", "checkout", "-b", branch_name])

    def get_current_branch(self):
        """Get the current branch name"""
        return self.run_git_command(["git", "branch", "--show-current"])

    def push(self, remote="origin", branch=None):
        """
        Push commits to remote

        Args:
            remote: Remote name
            branch: Branch name (defaults to current branch)

        Returns:
            Command output
        """
        if branch is None:
            branch = self.get_current_branch()

        return self.run_git_command(["git", "push", remote, branch])

    def auto_commit(self, task_description):
        """
        Automatically commit all changes

        Args:
            task_description: Description of the task/changes

        Returns:
            Commit result
        """
        if not self.config["auto_commit"]:
            print("[Git] Auto-commit is disabled")
            return None

        if not self.is_git_repo():
            self.init_repo()

        if not self.has_changes():
            print("[Git] No changes to commit")
            return None

        print("[Git] Staging changes...")
        self.add_all()

        print(f"[Git] Creating commit: {task_description[:50]}...")
        result = self.commit(task_description)

        if result:
            print("[Git] Commit created successfully!")
        else:
            print("[Git] Failed to create commit")

        return result

    def create_feature_branch(self, feature_name):
        """
        Create a feature branch based on the branch strategy

        Args:
            feature_name: Name of the feature

        Returns:
            Branch name
        """
        if self.config["branch_strategy"] != "feature-branches":
            return None

        # Clean the feature name for branch naming
        branch_name = f"feature/{feature_name.lower().replace(' ', '-')[:50]}"

        print(f"[Git] Creating feature branch: {branch_name}")
        self.create_branch(branch_name)

        return branch_name

    def complete_feature_workflow(self, feature_description, auto_push=False):
        """
        Complete workflow for feature development

        Args:
            feature_description: Description of the feature
            auto_push: Whether to automatically push to remote

        Returns:
            Workflow result
        """
        print("\n[Git] Starting feature development workflow...")

        # Create feature branch
        if self.config["branch_strategy"] == "feature-branches":
            self.create_feature_branch(feature_description)

        # Commit changes
        commit_result = self.auto_commit(feature_description)

        # Push if requested
        if auto_push and commit_result:
            print("[Git] Pushing to remote...")
            self.push()

        print("[Git] Feature workflow completed!")

        return {
            "branch": self.get_current_branch(),
            "commit": commit_result,
            "has_changes": self.has_changes()
        }
