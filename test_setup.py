"""
Test script to verify 5Senses setup is working correctly
"""

def test_imports():
    """Test that all required modules can be imported"""
    print("🧪 Testing imports...")
    
    try:
        import whisper
        print("✅ Whisper imported successfully")
    except ImportError as e:
        print(f"❌ Whisper import failed: {e}")
        return False
    
    try:
        import sounddevice as sd
        print("✅ SoundDevice imported successfully")
    except ImportError as e:
        print(f"❌ SoundDevice import failed: {e}")
        return False
    
    try:
        import azure.cognitiveservices.speech as speechsdk
        print("✅ Azure Speech SDK imported successfully")
    except ImportError as e:
        print(f"❌ Azure Speech SDK import failed: {e}")
        return False
    
    try:
        import pygame
        print("✅ Pygame imported successfully")
    except ImportError as e:
        print(f"❌ Pygame import failed: {e}")
        return False
    
    return True

def test_audio_devices():
    """Test audio device detection"""
    print("\n🎤 Testing audio devices...")
    
    try:
        import sounddevice as sd
        devices = sd.query_devices()
        print(f"✅ Found {len(devices)} audio devices")
        
        # Find default input device
        default_input = sd.default.device[0]
        if default_input is not None:
            print(f"✅ Default input device: {devices[default_input]['name']}")
        else:
            print("⚠️ No default input device found")
            
        return True
    except Exception as e:
        print(f"❌ Audio device test failed: {e}")
        return False

def test_whisper_model():
    """Test Whisper model loading"""
    print("\n🤖 Testing Whisper model...")
    
    try:
        import whisper
        print("Loading Whisper base model (this may take a moment)...")
        model = whisper.load_model("base")
        print("✅ Whisper model loaded successfully")
        return True
    except Exception as e:
        print(f"❌ Whisper model test failed: {e}")
        return False

def test_config():
    """Test configuration loading"""
    print("\n⚙️ Testing configuration...")
    
    try:
        import config
        print("✅ Configuration loaded successfully")
        print(f"   - Cache DB: {config.CACHE_DB_PATH}")
        print(f"   - Audio Cache: {config.AUDIO_CACHE_DIR}")
        print(f"   - Demo Mode: {config.DEMO_MODE}")
        return True
    except Exception as e:
        print(f"❌ Configuration test failed: {e}")
        return False

def test_events_data():
    """Test events data loading"""
    print("\n📊 Testing events data...")
    
    try:
        import json
        with open('events_data.json', 'r') as f:
            data = json.load(f)
        
        events = data.get('events', [])
        faqs = data.get('faqs', [])
        
        print(f"✅ Loaded {len(events)} events and {len(faqs)} FAQs")
        
        # Show sample event
        if events:
            sample = events[0]
            print(f"   Sample event: {sample['name']} at {sample['time']}")
        
        return True
    except Exception as e:
        print(f"❌ Events data test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("🚀 5Senses Setup Test")
    print("=" * 40)
    
    tests = [
        test_imports,
        test_audio_devices,
        test_config,
        test_events_data,
        test_whisper_model
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
        print()
    
    print("=" * 40)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! 5Senses is ready to go!")
        print("\nNext steps:")
        print("1. Set up your API keys in .env file")
        print("2. Run: python demo_script.py")
    else:
        print("⚠️ Some tests failed. Check the errors above.")
        print("\nTroubleshooting:")
        print("- Make sure all dependencies are installed")
        print("- Check your microphone permissions")
        print("- Verify API keys are set correctly")

if __name__ == "__main__":
    main()
