"""
Setup script for AutoGen Multi-Agent System
"""

import subprocess
import sys
import os


def check_python_version():
    """Check if Python version is compatible"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Python 3.8 or higher is required")
        print(f"   Current version: {version.major}.{version.minor}.{version.micro}")
        return False
    print(f"✓ Python version: {version.major}.{version.minor}.{version.micro}")
    return True


def install_dependencies():
    """Install required Python packages"""
    print("\nInstalling dependencies...")
    try:
        subprocess.check_call([
            sys.executable, "-m", "pip", "install", "-r", "requirements.txt"
        ])
        print("✓ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to install dependencies")
        return False


def check_git():
    """Check if Git is installed"""
    try:
        result = subprocess.run(
            ["git", "--version"],
            capture_output=True,
            text=True
        )
        if result.returncode == 0:
            print(f"✓ Git is installed: {result.stdout.strip()}")
            return True
    except FileNotFoundError:
        pass

    print("⚠  Git is not installed (optional, needed for Git automation)")
    print("   Download from: https://git-scm.com/downloads")
    return False


def check_api_key():
    """Check if OpenAI API key is set"""
    api_key = os.environ.get("OPENAI_API_KEY")
    if api_key and api_key != "your-api-key-here":
        print("✓ OpenAI API key is set")
        return True

    print("⚠  OpenAI API key not found")
    print("   Set it with: export OPENAI_API_KEY='your-key'")
    print("   Or use local models (see README.md)")
    return False


def create_env_file():
    """Create .env file from template if it doesn't exist"""
    if os.path.exists(".env"):
        print("✓ .env file already exists")
        return True

    if os.path.exists(".env.template"):
        print("\nCreating .env file from template...")
        with open(".env.template", "r") as template:
            content = template.read()
        with open(".env", "w") as env_file:
            env_file.write(content)
        print("✓ .env file created (please edit with your API keys)")
        return True

    print("⚠  No .env.template found")
    return False


def run_demo():
    """Run the demo example"""
    print("\n" + "="*80)
    choice = input("Would you like to run the demo? (y/n): ")
    if choice.lower() == 'y':
        print("\nRunning demo...")
        try:
            subprocess.check_call([
                sys.executable, "examples/example_demo.py"
            ])
        except subprocess.CalledProcessError:
            print("❌ Failed to run demo")


def main():
    """Main setup function"""
    print("\n" + "="*80)
    print("AutoGen Multi-Agent System - Setup")
    print("="*80 + "\n")

    # Check Python version
    if not check_python_version():
        sys.exit(1)

    # Install dependencies
    if not install_dependencies():
        sys.exit(1)

    # Check Git
    check_git()

    # Check API key
    check_api_key()

    # Create .env file
    create_env_file()

    # Summary
    print("\n" + "="*80)
    print("Setup Summary")
    print("="*80)
    print("""
✓ Setup completed!

Next steps:
1. Set your API key (or use local models):
   - export OPENAI_API_KEY='your-key'
   - OR install Ollama for local models

2. Run the demo:
   - py examples/example_demo.py

3. Try interactive mode:
   - py manager_interface.py

4. Read the documentation:
   - README.md - Full documentation
   - USAGE.md - Usage guide and examples

For help, see README.md or USAGE.md
    """)
    print("="*80 + "\n")

    # Optionally run demo
    run_demo()


if __name__ == "__main__":
    main()
