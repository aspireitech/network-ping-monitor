#!/bin/bash
# Quick Start Script for Linux/Mac
# Run this file to install and run the ping monitor

echo "========================================"
echo "Network Ping Monitor - Setup"
echo "========================================"
echo ""

# Check if Python is installed
echo "Checking Python installation..."
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python 3.7 or higher"
    exit 1
fi

python3 --version
echo ""

# Check if pip is installed
if ! command -v pip3 &> /dev/null; then
    echo "ERROR: pip3 is not installed"
    echo "Please install pip for Python 3"
    exit 1
fi

echo "Installing dependencies..."
pip3 install -r requirements.txt

if [ $? -eq 0 ]; then
    echo ""
    echo "Installation complete!"
    echo ""
    echo "Starting Network Ping Monitor..."
    echo "Access the web interface at: http://localhost:5000"
    echo ""
    echo "Press Ctrl+C to stop the server"
    echo ""
    
    # Check if we need sudo for ping
    if [ "$EUID" -ne 0 ]; then
        echo "Note: If ping fails, try running with sudo:"
        echo "sudo python3 main.py"
        echo ""
    fi
    
    python3 main.py
else
    echo ""
    echo "ERROR: Failed to install dependencies"
    exit 1
fi
