#!/usr/bin/env python3
"""
Ethical Twins - Startup Script
Starts the FastAPI backend server for the Ethical Twins application.
"""

import os
import sys
import subprocess
import webbrowser
from pathlib import Path

def check_dependencies():
    """Check if required dependencies are installed"""
    try:
        import fastapi
        import uvicorn
        import pydantic
        import numpy
        import faker
        print("✅ All dependencies are installed")
        return True
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("Please install dependencies with: pip install -r requirements.txt")
        return False

def start_backend():
    """Start the FastAPI backend server"""
    backend_path = Path(__file__).parent / "backend"
    os.chdir(backend_path)
    
    print("🚀 Starting Ethical Twins backend server...")
    print("📍 Backend running at: http://localhost:8000")
    print("📍 API docs available at: http://localhost:8000/docs")
    print("📍 Frontend available at: frontend/index.html")
    print("\n💡 To stop the server, press Ctrl+C")
    print("-" * 50)
    
    # Start the server
    subprocess.run([sys.executable, "main.py"])

def main():
    print("🏥 Ethical Twins - AI-Powered Healthcare Solution")
    print("=" * 50)
    
    if not check_dependencies():
        return
    
    # Open frontend in browser
    frontend_path = Path(__file__).parent / "frontend" / "index.html"
    if frontend_path.exists():
        print(f"🌐 Opening frontend: {frontend_path.absolute()}")
        webbrowser.open(f"file://{frontend_path.absolute()}")
    
    start_backend()

if __name__ == "__main__":
    main()