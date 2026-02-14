#!/bin/bash
# Quick installation script for Todoist JSON Exporter

set -e

echo "🚀 Installing Todoist JSON Exporter..."
echo ""

# Check Python version
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.7+ first."
    exit 1
fi

PYTHON_VERSION=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
echo "✅ Found Python $PYTHON_VERSION"

# Create virtual environment
echo ""
echo "📦 Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "🔌 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install -q --upgrade pip
pip install -q -r requirements.txt

echo ""
echo "✅ Installation complete!"
echo ""
echo "📝 Next steps:"
echo "1. Get your Todoist API token from: https://todoist.com/prefs/integrations"
echo "2. Set your token:"
echo "   export TODOIST_API_TOKEN='your_token_here'"
echo "   OR"
echo "   cp config.example.json config.json"
echo "   # Edit config.json and add your token"
echo ""
echo "3. Run your first export:"
echo "   source venv/bin/activate"
echo "   python todoist_exporter.py --filter 'today' --pretty"
echo ""
echo "📚 Read QUICKSTART.md for detailed instructions"
echo "🎯 Read BEST_PRACTICES.md to optimize your tasks for AI analysis"
echo ""
