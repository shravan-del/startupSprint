# 5Senses MVP Setup Guide

## Quick Start (5 minutes)

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure API Keys
Create a `.env` file with your API keys:
```bash
# Azure Speech Services (Free tier: 5 hours/month)
AZURE_SPEECH_KEY=your_azure_speech_key_here
AZURE_SPEECH_REGION=eastus

# Alternative: ElevenLabs (Free tier: 10k characters/month)
ELEVENLABS_API_KEY=your_elevenlabs_key_here
```

### 3. Get Free API Keys

#### Azure Speech Services (Recommended)
1. Go to [Azure Portal](https://portal.azure.com)
2. Create a free account
3. Create a "Speech Services" resource
4. Copy the key and region to your `.env` file

#### ElevenLabs (Alternative)
1. Go to [ElevenLabs](https://elevenlabs.io)
2. Sign up for free account
3. Get API key from dashboard
4. Add to `.env` file

### 4. Run the Demo
```bash
python demo_script.py
```

## Demo Modes

### Scripted Demo (Recommended for Video)
- Pre-recorded responses
- Consistent timing
- Perfect for video recording
- No microphone needed

### Live Demo (Interactive)
- Real voice recording
- Actual voice processing
- Requires microphone
- More impressive but less reliable

## Video Recording Setup

### Recommended Software
- **Screen Recording**: OBS Studio (free) or QuickTime (Mac)
- **Audio**: Built-in microphone or external USB mic
- **Editing**: iMovie (Mac) or DaVinci Resolve (free)

### Recording Settings
- **Resolution**: 1920x1080 (Full HD)
- **Frame Rate**: 30fps
- **Audio**: 44.1kHz, 16-bit
- **Duration**: 2-3 minutes max

### Demo Script for Video
1. **Opening (10 seconds)**
   - "Hi, I'm [Your Name] from 5Senses"
   - "We're building voice AI for accessibility"
   - "Let me show you how it works"

2. **Main Demo (60 seconds)**
   - Ask: "What events are happening today at Virginia Tech?"
   - Show transcription on screen
   - Play AI response
   - Ask: "What are the Disability Resource Center hours?"
   - Show response

3. **Closing (20 seconds)**
   - "5Senses ensures no student is left behind"
   - "Voice-first accessibility for campus life"
   - "Thank you!"

### Screen Layout for Video
- **Top Left**: Live transcription display
- **Center**: Application window
- **Bottom**: Subtitles for AI responses
- **Background**: Clean, professional setup

## Troubleshooting

### Common Issues
1. **"No module named 'whisper'"**
   - Run: `pip install openai-whisper`

2. **"Audio device not found"**
   - Check microphone permissions
   - Try different audio device

3. **"TTS not working"**
   - Check API keys in `.env`
   - Verify internet connection
   - Try different TTS service

4. **"Slow performance"**
   - Use smaller Whisper model: `whisper.load_model("tiny")`
   - Pre-generate common responses

### Performance Optimization
- Pre-generate TTS for common queries
- Use smaller Whisper model for faster transcription
- Cache frequently used responses
- Test with good microphone quality

## Demo Day Checklist

### Before Recording
- [ ] Test all functionality
- [ ] Check microphone quality
- [ ] Verify API keys work
- [ ] Practice demo script
- [ ] Set up clean recording environment

### During Recording
- [ ] Speak clearly and slowly
- [ ] Wait for AI responses
- [ ] Show confidence in the product
- [ ] Keep demo under 3 minutes
- [ ] Have backup plan if tech fails

### After Recording
- [ ] Edit video for clarity
- [ ] Add subtitles if needed
- [ ] Test video on different devices
- [ ] Prepare backup demo (scripted mode)
- [ ] Have elevator pitch ready

## Success Metrics for Judges

### Technical Feasibility
- ✅ Voice input works reliably
- ✅ AI responses are relevant
- ✅ System responds quickly (< 5 seconds)
- ✅ Audio quality is clear

### Impact Potential
- ✅ Solves real accessibility problem
- ✅ Targets specific user group (disabled students)
- ✅ Addresses campus-specific needs
- ✅ Shows clear value proposition

### Innovation
- ✅ Voice-first interface
- ✅ AI-powered query processing
- ✅ Accessibility-focused design
- ✅ Campus integration potential

## Next Steps After Demo

### Immediate (Post-Demo)
1. Gather feedback from judges
2. Note technical issues to fix
3. Plan user testing with disabled students
4. Prepare for next round (if applicable)

### Short-term (1-2 weeks)
1. Improve accuracy with more training data
2. Add more campus events and services
3. Test with real disabled students
4. Plan pilot program with VT

### Long-term (1-3 months)
1. Scale to full campus integration
2. Partner with Disability Resource Center
3. Expand to other universities
4. Build mobile app version
