#!/bin/bash

echo "🚀 Installing 5Senses dependencies for macOS..."

# Install PortAudio using Homebrew (if not already installed)
if ! command -v brew &> /dev/null; then
    echo "Installing Homebrew..."
    /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
fi

# Install PortAudio
echo "Installing PortAudio..."
brew install portaudio

# Install Python dependencies
echo "Installing Python dependencies..."
pip install -r requirements.txt

echo "✅ Installation complete!"
echo ""
echo "Next steps:"
echo "1. Create a .env file with your API keys"
echo "2. Run: python demo_script.py"
