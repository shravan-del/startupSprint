"""
5Senses Voice AI MVP - Main Application
A voice-first accessibility agent for college students with disabilities
"""

import whisper
import json
import sqlite3
import os
import wave
import sounddevice as sd
import numpy as np
import tempfile
from datetime import datetime, timedelta
from typing import List, Dict, Optional
import requests
import azure.cognitiveservices.speech as speechsdk
from config import *

class VoiceAI:
    def __init__(self):
        """Initialize the Voice AI system"""
        self.whisper_model = whisper.load_model("base")  # Fast model for demo
        self.speech_config = None
        self.events_data = self.load_events_data()
        self.cache_db = self.init_cache_db()
        self.audio_cache_dir = AUDIO_CACHE_DIR
        
        # Create audio cache directory
        os.makedirs(self.audio_cache_dir, exist_ok=True)
        
        # Initialize TTS
        self.init_tts()
        
    def load_events_data(self) -> Dict:
        """Load events and FAQ data from JSON"""
        try:
            with open('events_data.json', 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            print("Warning: events_data.json not found. Using empty dataset.")
            return {"events": [], "faqs": []}
    
    def init_cache_db(self) -> sqlite3.Connection:
        """Initialize SQLite cache database"""
        conn = sqlite3.connect(CACHE_DB_PATH)
        conn.execute('''
            CREATE TABLE IF NOT EXISTS query_cache (
                query_hash TEXT PRIMARY KEY,
                response_text TEXT,
                audio_file TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        conn.commit()
        return conn
    
    def init_tts(self):
        """Initialize Text-to-Speech service"""
        if AZURE_SPEECH_KEY:
            self.speech_config = speechsdk.SpeechConfig(
                subscription=AZURE_SPEECH_KEY, 
                region=AZURE_SPEECH_REGION
            )
            self.speech_config.speech_synthesis_voice_name = "en-US-AriaNeural"
            print("✓ Azure TTS initialized")
        else:
            print("⚠ No TTS service configured. Set AZURE_SPEECH_KEY in .env")
    
    def transcribe_audio(self, audio_file_path: str) -> str:
        """Convert speech to text using Whisper"""
        try:
            result = self.whisper_model.transcribe(audio_file_path)
            return result["text"].strip()
        except Exception as e:
            print(f"Transcription error: {e}")
            return ""
    
    def text_to_speech(self, text: str, voice_name: str = "en-US-AriaNeural") -> str:
        """Convert text to speech and return audio file path"""
        if not self.speech_config:
            print("TTS not available - returning text only")
            return None
            
        # Check cache first
        cache_key = f"{hash(text)}_{voice_name}"
        cached_audio = self.get_cached_audio(cache_key)
        if cached_audio and os.path.exists(cached_audio):
            return cached_audio
        
        try:
            # Generate new audio
            audio_file = os.path.join(self.audio_cache_dir, f"{cache_key}.wav")
            
            self.speech_config.speech_synthesis_voice_name = voice_name
            synthesizer = speechsdk.SpeechSynthesizer(
                speech_config=self.speech_config, 
                audio_config=None
            )
            
            result = synthesizer.speak_text_async(text).get()
            
            if result.reason == speechsdk.ResultReason.SynthesizingAudioCompleted:
                with open(audio_file, 'wb') as f:
                    f.write(result.audio_data)
                
                # Cache the audio file
                self.cache_audio(cache_key, text, audio_file)
                return audio_file
            else:
                print(f"TTS synthesis failed: {result.reason}")
                return None
                
        except Exception as e:
            print(f"TTS error: {e}")
            return None
    
    def get_cached_audio(self, cache_key: str) -> Optional[str]:
        """Get cached audio file path"""
        cursor = self.cache_db.execute(
            "SELECT audio_file FROM query_cache WHERE query_hash = ?", 
            (cache_key,)
        )
        result = cursor.fetchone()
        return result[0] if result else None
    
    def cache_audio(self, cache_key: str, text: str, audio_file: str):
        """Cache audio file and metadata"""
        self.cache_db.execute(
            "INSERT OR REPLACE INTO query_cache (query_hash, response_text, audio_file) VALUES (?, ?, ?)",
            (cache_key, text, audio_file)
        )
        self.cache_db.commit()
    
    def query_events(self, query: str) -> str:
        """Query events and FAQs based on user input"""
        query_lower = query.lower()
        today = datetime.now().strftime("%Y-%m-%d")
        tomorrow = (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d")
        
        # Check FAQs first
        for faq in self.events_data.get("faqs", []):
            if any(tag in query_lower for tag in faq["tags"]):
                return faq["answer"]
        
        # Query events
        matching_events = []
        
        for event in self.events_data.get("events", []):
            # Check date filters
            if "today" in query_lower and (event["date"] == today or event["date"] == "today"):
                matching_events.append(event)
            elif "tomorrow" in query_lower and (event["date"] == tomorrow or event["date"] == "tomorrow"):
                matching_events.append(event)
            elif "event" in query_lower or "happening" in query_lower:
                # General event query - show today's events
                if event["date"] == today or event["date"] == "today":
                    matching_events.append(event)
            else:
                # Keyword matching
                if any(tag in query_lower for tag in event["tags"]):
                    matching_events.append(event)
        
        if not matching_events:
            return "I don't have any events matching your request. Would you like me to connect you to student services?"
        
        # Format response
        if len(matching_events) == 1:
            event = matching_events[0]
            return f"There is 1 event: {event['name']} at {event['time']} in {event['location']}. {event.get('accessibility', '')}"
        else:
            response = f"There are {len(matching_events)} events: "
            for i, event in enumerate(matching_events):
                if i == len(matching_events) - 1:
                    response += f"and {event['name']} at {event['time']} in {event['location']}"
                else:
                    response += f"{event['name']} at {event['time']}, "
            return response
    
    def process_voice_input(self, audio_file_path: str) -> Dict:
        """Main processing pipeline: Audio -> Text -> Query -> Response -> Audio"""
        # Step 1: Transcribe audio
        print("🎤 Transcribing audio...")
        transcribed_text = self.transcribe_audio(audio_file_path)
        print(f"📝 Transcribed: {transcribed_text}")
        
        if not transcribed_text:
            return {
                "transcribed": "",
                "response": "I couldn't understand your request. Please try again.",
                "audio_file": None
            }
        
        # Step 2: Query events/FAQs
        print("🔍 Querying events...")
        response_text = self.query_events(transcribed_text)
        print(f"💬 Response: {response_text}")
        
        # Step 3: Generate speech
        print("🔊 Generating speech...")
        audio_file = self.text_to_speech(response_text)
        
        return {
            "transcribed": transcribed_text,
            "response": response_text,
            "audio_file": audio_file
        }
    
    def record_audio(self, duration: int = 5) -> str:
        """Record audio from microphone using sounddevice"""
        RATE = 16000
        CHANNELS = 1
        
        print(f"🎤 Recording for {duration} seconds...")
        
        # Record audio
        audio_data = sd.rec(int(duration * RATE), samplerate=RATE, channels=CHANNELS, dtype=np.int16)
        sd.wait()  # Wait until recording is finished
        
        print("✓ Recording complete")
        
        # Save to temporary file
        with tempfile.NamedTemporaryFile(delete=False, suffix='.wav') as tmp_file:
            wf = wave.open(tmp_file.name, 'wb')
            wf.setnchannels(CHANNELS)
            wf.setsampwidth(2)  # 2 bytes for int16
            wf.setframerate(RATE)
            wf.writeframes(audio_data.tobytes())
            wf.close()
            return tmp_file.name
    
    def play_audio(self, audio_file_path: str):
        """Play audio file using sounddevice"""
        if not audio_file_path or not os.path.exists(audio_file_path):
            print("No audio file to play")
            return
        
        try:
            # Read the audio file
            with wave.open(audio_file_path, 'rb') as wf:
                audio_data = wf.readframes(wf.getnframes())
                sample_rate = wf.getframerate()
                channels = wf.getnchannels()
                
                # Convert to numpy array
                audio_array = np.frombuffer(audio_data, dtype=np.int16)
                if channels == 2:
                    audio_array = audio_array.reshape(-1, 2)
                
                # Play the audio
                sd.play(audio_array, samplerate=sample_rate)
                sd.wait()  # Wait until playback is finished
                
        except Exception as e:
            print(f"Audio playback error: {e}")
            print("Trying pygame fallback...")
            try:
                import pygame
                pygame.mixer.init()
                pygame.mixer.music.load(audio_file_path)
                pygame.mixer.music.play()
                
                # Wait for playback to complete
                while pygame.mixer.music.get_busy():
                    pygame.time.wait(100)
            except ImportError:
                print("pygame not available for audio playback")
                print("Install with: pip install pygame")
            except Exception as e2:
                print(f"Pygame fallback error: {e2}")

def main():
    """Main demo function"""
    print("🚀 5Senses Voice AI MVP - Starting Demo")
    print("=" * 50)
    
    # Initialize Voice AI
    ai = VoiceAI()
    
    print("\n📋 Available demo queries:")
    print("• 'What events are happening today?'")
    print("• 'What are the Disability Resource Center hours?'")
    print("• 'Tell me about basketball games'")
    print("• 'What clubs are available?'")
    
    print("\n🎯 Demo Mode: Recording 5-second audio samples")
    print("Press Enter to start recording...")
    input()
    
    try:
        while True:
            # Record audio
            audio_file = ai.record_audio(duration=5)
            
            # Process the audio
            result = ai.process_voice_input(audio_file)
            
            # Display results
            print(f"\n📝 You said: '{result['transcribed']}'")
            print(f"🤖 AI Response: '{result['response']}'")
            
            # Play response audio
            if result['audio_file']:
                print("🔊 Playing response...")
                ai.play_audio(result['audio_file'])
            
            # Clean up
            os.unlink(audio_file)
            
            print("\n" + "="*50)
            print("Press Enter to continue or Ctrl+C to exit...")
            input()
            
    except KeyboardInterrupt:
        print("\n👋 Demo ended. Thanks for trying 5Senses!")
    except Exception as e:
        print(f"\n❌ Error: {e}")

if __name__ == "__main__":
    main()
