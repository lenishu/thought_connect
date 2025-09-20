#!/usr/bin/env python3
"""
Simple script to run the ThoughtNet Streamlit app
"""

import subprocess
import sys
import os


def main():
    """Run the Streamlit app"""

    # Check if streamlit is installed
    try:
        import streamlit
    except ImportError:
        print("❌ Streamlit not found. Installing requirements...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])

    # Run the app
    print("🚀 Starting ThoughtNet...")
    print("📱 The app will open in your browser automatically")
    print("🔗 If it doesn't open, visit: http://localhost:8501")
    print("⏹️  Press Ctrl+C to stop the server")
    print("-" * 50)

    try:
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", "app.py",
            "--server.port", "8501",
            "--browser.gatherUsageStats", "false"
        ])
    except KeyboardInterrupt:
        print("\n👋 Thanks for using ThoughtNet!")
    except Exception as e:
        print(f"❌ Error running app: {e}")
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())