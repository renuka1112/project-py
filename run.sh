#!/bin/bash
# CaptureMoments Photography Booking Platform - Linux/Mac Setup & Run Script

echo ""
echo "===================================================="
echo "  CaptureMoments Photography Booking Platform"
echo "===================================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null
then
    echo "Error: Python 3 is not installed"
    echo "Please install Python 3.8 or higher"
    exit 1
fi

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install requirements
echo ""
echo "Installing dependencies..."
pip install -r requirements.txt

# Create database and sample data
echo ""
echo "Creating database and sample data..."
python populate_sample_data.py

# Run the application
echo ""
echo "===================================================="
echo "  Starting CaptureMoments Application..."
echo "===================================================="
echo ""
echo "  The application will be available at:"
echo "  http://localhost:5000"
echo ""
echo "  Sample Login Credentials:"
echo "  - Client: john_smith / password123"
echo "  - Photographer: photographer_sarah / password123"
echo ""
echo "  Press Ctrl+C to stop the server"
echo "===================================================="
echo ""

python app.py
