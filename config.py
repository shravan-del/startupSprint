"""
Configuration file for 5Senses MVP
"""
import os
from dotenv import load_dotenv

load_dotenv()

# Azure Speech Services Configuration
AZURE_SPEECH_KEY = os.getenv('AZURE_SPEECH_KEY', '')
AZURE_SPEECH_REGION = os.getenv('AZURE_SPEECH_REGION', 'eastus')

# ElevenLabs Configuration (Alternative TTS)
ELEVENLABS_API_KEY = os.getenv('ELEVENLABS_API_KEY', '')

# Cache settings
CACHE_DB_PATH = 'cache.db'
AUDIO_CACHE_DIR = 'audio_cache'

# Demo settings
DEMO_MODE = True
MAX_RESPONSE_LENGTH = 200  # characters
