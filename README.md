# 5Senses - Voice AI Accessibility Agent

**"No student should be left behind — 5Senses gives every student a voice-first way to discover and access campus life."**

## 🎯 What is 5Senses?

5Senses is a voice AI accessibility agent designed for college students with disabilities. It helps students discover campus events and services through natural voice interaction, breaking down accessibility barriers that often prevent disabled students from fully participating in campus life.

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Microphone (for live demo)
- Internet connection (for TTS services)

### Installation
```bash
# Clone the repository
git clone <your-repo-url>
cd startupSprint

# Install dependencies
pip install -r requirements.txt

# Set up API keys (see setup_guide.md)
cp .env.example .env
# Edit .env with your API keys
```

### Run Demo
```bash
python demo_script.py
```

## 🎬 Demo Modes

### 1. Scripted Demo (Recommended for Video)
- Pre-recorded responses for consistent timing
- Perfect for video recording
- No microphone required
- Run: `python demo_script.py` → Choose option 1

### 2. Live Demo (Interactive)
- Real voice recording and processing
- More impressive but requires good microphone
- Run: `python demo_script.py` → Choose option 2

## 🏗️ Architecture

```
Voice Input → Whisper ASR → Query Engine → TTS → Voice Output
     ↓              ↓           ↓         ↓        ↓
Microphone → Text → JSON Data → Azure TTS → Speaker
```

### Key Components
- **Speech-to-Text**: OpenAI Whisper (local, fast)
- **Query Engine**: JSON-based event/FAQ matching
- **Text-to-Speech**: Azure Cognitive Services
- **Caching**: SQLite for response caching
- **Data**: Virginia Tech events and accessibility services

## 📊 Demo Data

The system includes sample data for Virginia Tech:
- **Events**: Startup Sprint, basketball games, club fair
- **FAQs**: Disability Resource Center hours, accommodations
- **Accessibility**: Wheelchair access, ASL interpreters, quiet rooms

## 🎥 Video Demo Script

### Opening (10 seconds)
"Hi, I'm [Name] from 5Senses. We're building voice AI for accessibility. Let me show you how it works."

### Main Demo (60 seconds)
1. **Query**: "What events are happening today at Virginia Tech?"
   - **Response**: "There are 2 events: Startup Sprint Kickoff at 10 AM in GLC Auditorium, and a basketball game at 7 PM in Cassell Coliseum."

2. **Query**: "What are the Disability Resource Center hours?"
   - **Response**: "The Disability Resource Center is open Monday through Friday from 8 AM to 5 PM."

### Closing (20 seconds)
"5Senses ensures no student is left behind. Voice-first accessibility for campus life. Thank you!"

## 🔧 Configuration

### Required API Keys
- **Azure Speech Services**: Free tier (5 hours/month)
- **Alternative**: ElevenLabs (10k characters/month)

### Environment Variables
```bash
AZURE_SPEECH_KEY=your_key_here
AZURE_SPEECH_REGION=eastus
```

## 📱 Features

### Core Functionality
- ✅ Voice input processing
- ✅ Event discovery and filtering
- ✅ FAQ responses
- ✅ Accessibility information
- ✅ Response caching
- ✅ Multiple voice options

### Demo Features
- ✅ Pre-scripted responses
- ✅ Live voice recording
- ✅ Audio playback
- ✅ Error handling
- ✅ Performance optimization

## 🎯 Target Users

- **Visual impairments**: Voice-first interface
- **Mobility disabilities**: Hands-free operation
- **Neurodiverse students**: Clear, structured responses
- **Hearing impairments**: Visual transcript display

## 🏆 Competition Pitch

### Problem
Disabled students miss out on campus opportunities due to accessibility barriers in event discovery and navigation.

### Solution
5Senses provides voice-first access to campus life, ensuring every student can participate fully.

### Impact
- **Immediate**: Help current disabled students access campus events
- **Scalable**: Expand to other universities
- **Sustainable**: Partner with disability services

### Innovation
- Voice-first accessibility design
- AI-powered campus integration
- Real-time event discovery
- Accessibility-focused user experience

## 📈 Next Steps

### Immediate (Post-Demo)
1. Gather judge feedback
2. Plan user testing with disabled students
3. Prepare for next competition round

### Short-term (1-2 weeks)
1. Improve accuracy with more data
2. Add more campus services
3. Test with real users
4. Plan pilot program

### Long-term (1-3 months)
1. Full campus integration
2. Mobile app development
3. Multi-university expansion
4. Partnership with disability services

## 🤝 Contributing

This is a hackathon MVP. For production development:
1. Add comprehensive error handling
2. Implement user authentication
3. Scale data storage
4. Add accessibility testing
5. Integrate with campus systems

## 📄 License

MIT License - See LICENSE file for details

## 🙏 Acknowledgments

- Virginia Tech for hosting Startup Sprint 2025
- OpenAI for Whisper ASR
- Microsoft Azure for TTS services
- Disability Resource Center for inspiration
