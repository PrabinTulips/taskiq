#!/usr/bin/env python3
"""
Quick Launch Script for Figure Series Learning Platform
======================================================

This script provides an easy way to start the application with various options.
"""

import sys
import os
import subprocess
import argparse

def check_dependencies():
    """Check if all required dependencies are installed"""
    try:
        import flask
        import matplotlib
        import numpy
        print("✅ All dependencies are installed")
        return True
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("📦 Please install dependencies: pip install -r requirements.txt")
        return False

def run_demo():
    """Run the demonstration script"""
    print("🚀 Running Figure Series Demo...")
    try:
        subprocess.run([sys.executable, "demo.py"], check=True)
    except subprocess.CalledProcessError:
        print("❌ Demo failed to run")
        return False
    return True

def run_web_app(host="127.0.0.1", port=5000, debug=False):
    """Run the web application"""
    print(f"🌐 Starting web application at http://{host}:{port}")
    
    # Set environment variables
    os.environ['FLASK_APP'] = 'app.py'
    if debug:
        os.environ['FLASK_ENV'] = 'development'
        os.environ['FLASK_DEBUG'] = '1'
    
    try:
        from app import app
        app.run(host=host, port=port, debug=debug)
    except Exception as e:
        print(f"❌ Failed to start web application: {e}")
        return False
    
    return True

def install_dependencies():
    """Install required dependencies"""
    print("📦 Installing dependencies...")
    try:
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], check=True)
        print("✅ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to install dependencies")
        return False

def main():
    parser = argparse.ArgumentParser(description="Figure Series Learning Platform Launcher")
    parser.add_argument("--demo", action="store_true", help="Run demonstration script")
    parser.add_argument("--install", action="store_true", help="Install dependencies")
    parser.add_argument("--host", default="127.0.0.1", help="Host address (default: 127.0.0.1)")
    parser.add_argument("--port", type=int, default=5000, help="Port number (default: 5000)")
    parser.add_argument("--debug", action="store_true", help="Run in debug mode")
    
    args = parser.parse_args()
    
    print("🎯 Figure Series Learning Platform Launcher")
    print("=" * 50)
    
    # Install dependencies if requested
    if args.install:
        if not install_dependencies():
            sys.exit(1)
        return
    
    # Check dependencies
    if not check_dependencies():
        print("💡 Tip: Run with --install to install dependencies automatically")
        sys.exit(1)
    
    # Run demo if requested
    if args.demo:
        if not run_demo():
            sys.exit(1)
        return
    
    # Run web application (default)
    print("🎓 Starting Figure Series Learning Platform...")
    print(f"📱 Open your browser to: http://{args.host}:{args.port}")
    print("🔄 Press Ctrl+C to stop the server")
    print()
    
    try:
        run_web_app(args.host, args.port, args.debug)
    except KeyboardInterrupt:
        print("\n👋 Shutting down gracefully...")

if __name__ == "__main__":
    main()
