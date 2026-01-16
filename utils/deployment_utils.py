"""
Deployment Utilities - Automate deployment processes
"""

import subprocess
import os
from configs.config import DEPLOYMENT_CONFIG


class DeploymentManager:
    """Manages deployment operations for the multi-agent system"""

    def __init__(self):
        """Initialize Deployment Manager"""
        self.config = DEPLOYMENT_CONFIG

    def run_command(self, command):
        """
        Run a shell command

        Args:
            command: Command as a list

        Returns:
            Command output
        """
        try:
            result = subprocess.run(
                command,
                capture_output=True,
                text=True,
                check=True
            )
            return result.stdout.strip()
        except subprocess.CalledProcessError as e:
            print(f"[Deployment Error] {e.stderr}")
            return None

    def deploy_vercel(self, production=True):
        """
        Deploy to Vercel

        Args:
            production: Deploy to production (True) or preview (False)

        Returns:
            Deployment URL
        """
        print("[Vercel] Starting deployment...")

        command = ["vercel"]
        if production:
            command.append("--prod")
        command.append("--yes")

        result = self.run_command(command)

        if result:
            print("[Vercel] Deployment successful!")
            # Extract URL from output
            lines = result.split("\n")
            for line in lines:
                if "https://" in line:
                    print(f"[Vercel] URL: {line.strip()}")

        return result

    def deploy_netlify(self, production=True):
        """
        Deploy to Netlify

        Args:
            production: Deploy to production (True) or draft (False)

        Returns:
            Deployment result
        """
        print("[Netlify] Starting deployment...")

        command = ["netlify", "deploy"]
        if production:
            command.append("--prod")

        result = self.run_command(command)

        if result:
            print("[Netlify] Deployment successful!")

        return result

    def deploy_aws(self):
        """
        Deploy to AWS (placeholder for custom AWS deployment)

        Returns:
            Deployment result
        """
        print("[AWS] Starting deployment...")
        print("[AWS] Custom AWS deployment not implemented")
        print("[AWS] Please configure your AWS deployment script")
        return None

    def deploy_docker(self):
        """
        Build and deploy Docker container

        Returns:
            Deployment result
        """
        print("[Docker] Building container...")

        # Build Docker image
        build_result = self.run_command([
            "docker", "build", "-t", "autogen-app", "."
        ])

        if not build_result:
            return None

        print("[Docker] Running container...")

        # Run container
        run_result = self.run_command([
            "docker", "run", "-d", "-p", "3000:3000", "autogen-app"
        ])

        if run_result:
            print("[Docker] Container running!")
            print("[Docker] Access at http://localhost:3000")

        return run_result

    def deploy(self, platform=None, production=True):
        """
        Deploy to specified platform

        Args:
            platform: Deployment platform (defaults to config setting)
            production: Deploy to production environment

        Returns:
            Deployment result
        """
        if not self.config["auto_deploy"]:
            print("[Deployment] Auto-deploy is disabled")
            return None

        platform = platform or self.config["platform"]

        print(f"\n[Deployment] Deploying to {platform}...")

        if platform == "vercel":
            return self.deploy_vercel(production)
        elif platform == "netlify":
            return self.deploy_netlify(production)
        elif platform == "aws":
            return self.deploy_aws()
        elif platform == "docker":
            return self.deploy_docker()
        else:
            print(f"[Deployment] Unknown platform: {platform}")
            return None

    def run_tests(self):
        """
        Run tests before deployment

        Returns:
            Test result
        """
        print("[Tests] Running test suite...")

        # Try different test commands
        test_commands = [
            ["npm", "test"],
            ["pytest"],
            ["python", "-m", "pytest"],
            ["py", "-m", "pytest"],
        ]

        for command in test_commands:
            result = self.run_command(command)
            if result is not None:
                print("[Tests] Tests passed!")
                return True

        print("[Tests] No test command found or tests failed")
        return False

    def build_project(self):
        """
        Build the project before deployment

        Returns:
            Build result
        """
        print("[Build] Building project...")

        # Try different build commands
        build_commands = [
            ["npm", "run", "build"],
            ["yarn", "build"],
            ["python", "setup.py", "build"],
        ]

        for command in build_commands:
            result = self.run_command(command)
            if result is not None:
                print("[Build] Build successful!")
                return True

        print("[Build] No build command found or build failed")
        return False

    def full_deployment_workflow(self, run_tests=True, build=True):
        """
        Complete deployment workflow with tests and build

        Args:
            run_tests: Run tests before deployment
            build: Build project before deployment

        Returns:
            Deployment result
        """
        print("\n[Deployment] Starting full deployment workflow...")

        # Run tests
        if run_tests:
            if not self.run_tests():
                print("[Deployment] Tests failed, aborting deployment")
                return None

        # Build project
        if build:
            if not self.build_project():
                print("[Deployment] Build failed, aborting deployment")
                return None

        # Deploy
        result = self.deploy()

        if result:
            print("[Deployment] Workflow completed successfully!")
        else:
            print("[Deployment] Workflow failed")

        return result
