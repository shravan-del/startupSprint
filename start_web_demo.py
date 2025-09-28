#!/usr/bin/env python3
"""
5Senses Web Demo Launcher
Starts the captivating web interface for video recording
"""

import subprocess
import sys
import time
import webbrowser
from pathlib import Path

def check_dependencies():
    """Check if required packages are installed"""
    try:
        import flask
        import whisper
        import sounddevice
        print("✅ All dependencies found")
        return True
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("Run: pip install -r requirements.txt")
        return False

def start_web_demo():
    """Start the web demo"""
    print("🚀 Starting 5Senses Web Demo...")
    print("=" * 50)
    
    # Check dependencies
    if not check_dependencies():
        return
    
    # Start Flask app
    try:
        print("🌐 Launching web interface...")
        print("📱 Opening browser to: http://localhost:8080")
        print("🎬 Perfect for video recording!")
        print("\nPress Ctrl+C to stop the demo")
        print("=" * 50)
        
        # Open browser after a short delay
        def open_browser():
            time.sleep(2)
            webbrowser.open('http://localhost:8080')
        
        import threading
        threading.Thread(target=open_browser, daemon=True).start()
        
        # Start Flask app
        from app import app
        app.run(debug=False, host='0.0.0.0', port=5000)
        
    except KeyboardInterrupt:
        print("\n👋 Demo stopped. Thanks for trying 5Senses!")
    except Exception as e:
        print(f"❌ Error starting demo: {e}")

if __name__ == "__main__":
    start_web_demo()
