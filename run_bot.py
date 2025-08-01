#!/usr/bin/env python3
"""
Quick start script for Binance Trading Bot
This script checks prerequisites and starts the bot
"""

import os
import sys
import subprocess
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        print(f"Current version: {sys.version}")
        return False
    print(f"✅ Python version: {sys.version.split()[0]}")
    return True

def check_dependencies():
    """Check if required packages are installed"""
    required_packages = [
        'streamlit', 'pandas', 'numpy', 'plotly', 
        'python-binance', 'ta', 'python-dotenv', 'pytz'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package.replace('-', '_'))
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print(f"❌ Missing packages: {', '.join(missing_packages)}")
        print("Installing missing packages...")
        
        try:
            subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'])
            print("✅ Dependencies installed successfully")
            return True
        except subprocess.CalledProcessError:
            print("❌ Failed to install dependencies")
            print("Please run: pip install -r requirements.txt")
            return False
    
    print("✅ All dependencies are installed")
    return True

def check_env_file():
    """Check if .env file exists and has API keys"""
    env_file = Path('.env')
    
    if not env_file.exists():
        print("⚠️ .env file not found")
        print("Creating .env file from template...")
        
        try:
            # Copy example file
            if Path('env_example.txt').exists():
                with open('env_example.txt', 'r') as f:
                    content = f.read()
                
                with open('.env', 'w') as f:
                    f.write(content)
                
                print("✅ .env file created")
                print("⚠️ Please edit .env file with your Binance API keys")
                return False
            else:
                print("❌ env_example.txt not found")
                return False
        except Exception as e:
            print(f"❌ Failed to create .env file: {e}")
            return False
    
    # Check if API keys are configured
    try:
        with open('.env', 'r') as f:
            content = f.read()
        
        if 'your_binance_api_key_here' in content or 'your_binance_secret_key_here' in content:
            print("⚠️ API keys not configured in .env file")
            print("Please edit .env file with your actual Binance API keys")
            return False
        
        print("✅ .env file configured")
        return True
        
    except Exception as e:
        print(f"❌ Error reading .env file: {e}")
        return False

def run_tests():
    """Run basic tests to ensure everything works"""
    print("\n🔍 Running basic tests...")
    
    try:
        result = subprocess.run([sys.executable, 'test_bot.py'], 
                              capture_output=True, text=True, timeout=30)
        
        if result.returncode == 0:
            print("✅ Basic tests passed")
            return True
        else:
            print("⚠️ Some tests failed, but continuing...")
            print(result.stdout)
            return True  # Continue anyway
            
    except subprocess.TimeoutExpired:
        print("⚠️ Tests timed out, continuing...")
        return True
    except Exception as e:
        print(f"⚠️ Could not run tests: {e}")
        return True

def start_bot():
    """Start the Streamlit application"""
    print("\n🚀 Starting Binance Trading Bot...")
    print("The bot will open in your web browser")
    print("Press Ctrl+C to stop the bot")
    
    try:
        subprocess.run([sys.executable, '-m', 'streamlit', 'run', 'app.py'])
    except KeyboardInterrupt:
        print("\n👋 Bot stopped by user")
    except Exception as e:
        print(f"❌ Failed to start bot: {e}")

def main():
    """Main function"""
    print("🔥 Binance Trading Bot - Quick Start")
    print("=" * 50)
    
    # Check prerequisites
    if not check_python_version():
        return
    
    if not check_dependencies():
        return
    
    if not check_env_file():
        print("\n📝 Setup Instructions:")
        print("1. Get your Binance API keys from: https://www.binance.com/en/my/settings/api-management")
        print("2. Edit .env file and add your API keys")
        print("3. Run this script again")
        return
    
    # Run tests
    run_tests()
    
    # Start bot
    start_bot()

if __name__ == "__main__":
    main() 