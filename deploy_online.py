#!/usr/bin/env python3
"""
🚀 Online Deployment Script for Binance Trading Bot
This script helps you deploy your bot to various online platforms.
"""

import os
import sys
import subprocess
import webbrowser
from pathlib import Path

def print_banner():
    """Print a beautiful banner for the deployment script."""
    print("""
    ╔══════════════════════════════════════════════════════════════╗
    ║                    🚀 BINANCE TRADING BOT                    ║
    ║                     Online Deployment                        ║
    ╚══════════════════════════════════════════════════════════════╝
    """)

def check_git_installed():
    """Check if Git is installed on the system."""
    try:
        subprocess.run(['git', '--version'], check=True, capture_output=True)
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False

def check_git_repo():
    """Check if current directory is a Git repository."""
    try:
        subprocess.run(['git', 'status'], check=True, capture_output=True)
        return True
    except subprocess.CalledProcessError:
        return False

def initialize_git_repo():
    """Initialize a new Git repository."""
    print("🔧 Initializing Git repository...")
    try:
        subprocess.run(['git', 'init'], check=True)
        subprocess.run(['git', 'add', '.'], check=True)
        subprocess.run(['git', 'commit', '-m', 'Initial commit: Binance Trading Bot'], check=True)
        print("✅ Git repository initialized successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error initializing Git repository: {e}")
        return False

def check_env_file():
    """Check if .env file exists and has API keys."""
    env_file = Path('.env')
    if not env_file.exists():
        print("⚠️  Warning: .env file not found!")
        print("   Please create a .env file with your Binance API keys:")
        print("   BINANCE_API_KEY=your_api_key_here")
        print("   BINANCE_SECRET_KEY=your_secret_key_here")
        return False
    
    with open(env_file, 'r') as f:
        content = f.read()
        if 'BINANCE_API_KEY' in content and 'BINANCE_SECRET_KEY' in content:
            print("✅ .env file found with API keys!")
            return True
        else:
            print("⚠️  .env file exists but API keys may be missing!")
            return False

def create_github_repo_instructions():
    """Provide instructions for creating a GitHub repository."""
    print("\n📋 GitHub Repository Setup Instructions:")
    print("1. Go to https://github.com/new")
    print("2. Repository name: binance-trading-bot")
    print("3. Make it Public (for free deployment)")
    print("4. Don't initialize with README (we already have one)")
    print("5. Click 'Create repository'")
    print("\nAfter creating the repository, run these commands:")
    print("git remote add origin https://github.com/YOUR_USERNAME/binance-trading-bot.git")
    print("git branch -M main")
    print("git push -u origin main")

def deploy_streamlit_cloud():
    """Provide instructions for Streamlit Cloud deployment."""
    print("\n🌐 Streamlit Cloud Deployment:")
    print("1. Go to https://share.streamlit.io")
    print("2. Sign in with your GitHub account")
    print("3. Click 'New app'")
    print("4. Repository: YOUR_USERNAME/binance-trading-bot")
    print("5. Main file path: app.py")
    print("6. Click 'Deploy'")
    print("\nAfter deployment, configure secrets:")
    print("1. Go to your app dashboard")
    print("2. Settings → Secrets")
    print("3. Add your API keys in TOML format:")
    print("   BINANCE_API_KEY = 'your_api_key_here'")
    print("   BINANCE_SECRET_KEY = 'your_secret_key_here'")

def deploy_railway():
    """Provide instructions for Railway deployment."""
    print("\n🚂 Railway Deployment:")
    print("1. Go to https://railway.app")
    print("2. Sign in with GitHub")
    print("3. Click 'New Project'")
    print("4. Select 'Deploy from GitHub repo'")
    print("5. Choose your repository")
    print("6. Railway will auto-detect it's a Python app")
    print("\nConfigure environment variables:")
    print("1. Go to your project dashboard")
    print("2. Variables tab")
    print("3. Add BINANCE_API_KEY and BINANCE_SECRET_KEY")

def check_requirements():
    """Check if all required files exist."""
    required_files = [
        'app.py',
        'requirements.txt',
        'config.py',
        'binance_client.py',
        'indicators.py',
        'strategy_analyzer.py',
        'README.md'
    ]
    
    missing_files = []
    for file in required_files:
        if not Path(file).exists():
            missing_files.append(file)
    
    if missing_files:
        print(f"❌ Missing required files: {', '.join(missing_files)}")
        return False
    
    print("✅ All required files found!")
    return True

def main():
    """Main deployment function."""
    print_banner()
    
    print("🔍 Checking deployment requirements...")
    
    # Check if all files exist
    if not check_requirements():
        print("❌ Please ensure all required files are present before deploying.")
        return
    
    # Check Git installation
    if not check_git_installed():
        print("❌ Git is not installed. Please install Git first:")
        print("   Windows: https://git-scm.com/download/win")
        print("   Mac: brew install git")
        print("   Linux: sudo apt install git")
        return
    
    # Check if Git repo exists
    if not check_git_repo():
        print("📁 No Git repository found. Initializing...")
        if not initialize_git_repo():
            return
    
    # Check .env file
    check_env_file()
    
    print("\n🎯 Choose your deployment platform:")
    print("1. Streamlit Cloud (Recommended - Free)")
    print("2. Railway (Free tier available)")
    print("3. GitHub Repository Setup Only")
    print("4. View all options")
    
    choice = input("\nEnter your choice (1-4): ").strip()
    
    if choice == "1":
        deploy_streamlit_cloud()
    elif choice == "2":
        deploy_railway()
    elif choice == "3":
        create_github_repo_instructions()
    elif choice == "4":
        print("\n📚 All Deployment Options:")
        print("• Streamlit Cloud: https://share.streamlit.io")
        print("• Railway: https://railway.app")
        print("• Heroku: https://heroku.com")
        print("• VPS: DigitalOcean, AWS, Google Cloud")
        print("• Google Colab: https://colab.research.google.com")
        print("\n📖 For detailed instructions, see: deployment_guide.md")
    else:
        print("❌ Invalid choice. Please run the script again.")
    
    print("\n🎉 Deployment instructions completed!")
    print("📖 For detailed step-by-step guide, see: deployment_guide.md")
    print("🔧 For troubleshooting, see: README.md")

if __name__ == "__main__":
    main() 