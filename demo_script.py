"""
5Senses Demo Script - Pre-scripted interactions for video recording
"""

from voice_ai import VoiceAI
import time
import os

class DemoScript:
    def __init__(self):
        self.ai = VoiceAI()
        self.demo_queries = [
            {
                "input": "What events are happening today at Virginia Tech?",
                "expected_response": "There are 2 events: Startup Sprint Kickoff at 10:00 AM in GLC Auditorium, and Basketball Game vs Duke at 7:00 PM in Cassell Coliseum.",
                "description": "Main demo query - shows today's events"
            },
            {
                "input": "What are the Disability Resource Center hours?",
                "expected_response": "The Disability Resource Center is open Monday through Friday from 8 AM to 5 PM. They're located in the Student Services Building, Room 230.",
                "description": "FAQ query - shows accessibility services"
            },
            {
                "input": "Tell me about basketball games",
                "expected_response": "There is 1 event: Basketball Game vs Duke at 7:00 PM in Cassell Coliseum. Wheelchair accessible seating available.",
                "description": "Keyword search - demonstrates filtering"
            }
        ]
    
    def run_scripted_demo(self):
        """Run pre-scripted demo with text-to-speech simulation"""
        print("🎬 5Senses Demo Script - Startup Sprint 2025")
        print("=" * 60)
        
        for i, query in enumerate(self.demo_queries, 1):
            print(f"\n📝 Demo Query {i}: {query['description']}")
            print(f"🎤 User Input: '{query['input']}'")
            
            # Simulate processing time
            print("⏳ Processing... (2 seconds)")
            time.sleep(2)
            
            # Get AI response
            response = self.ai.query_events(query['input'])
            print(f"🤖 AI Response: '{response}'")
            
            # Generate and play audio
            audio_file = self.ai.text_to_speech(response)
            if audio_file:
                print("🔊 Playing AI response...")
                self.ai.play_audio(audio_file)
            
            print(f"✅ Expected: '{query['expected_response']}'")
            print("-" * 60)
            
            if i < len(self.demo_queries):
                input("Press Enter for next demo...")
    
    def run_live_demo(self):
        """Run live demo with actual voice recording"""
        print("🎬 5Senses Live Demo - Startup Sprint 2025")
        print("=" * 60)
        print("This demo will record your voice and respond with AI-generated speech.")
        print("Make sure your microphone is working!")
        
        input("\nPress Enter to start live demo...")
        
        try:
            while True:
                print("\n🎤 Recording 5-second audio sample...")
                print("Speak clearly into your microphone...")
                
                # Record audio
                audio_file = self.ai.record_audio(duration=5)
                
                # Process
                result = self.ai.process_voice_input(audio_file)
                
                # Display results
                print(f"\n📝 Transcribed: '{result['transcribed']}'")
                print(f"🤖 Response: '{result['response']}'")
                
                # Play response
                if result['audio_file']:
                    print("🔊 Playing response...")
                    self.ai.play_audio(result['audio_file'])
                
                # Clean up
                os.unlink(audio_file)
                
                print("\n" + "="*60)
                continue_demo = input("Continue demo? (y/n): ").lower()
                if continue_demo != 'y':
                    break
                    
        except KeyboardInterrupt:
            print("\n👋 Demo ended.")
        except Exception as e:
            print(f"\n❌ Error: {e}")

def main():
    """Main demo script runner"""
    demo = DemoScript()
    
    print("Choose demo mode:")
    print("1. Scripted Demo (pre-recorded responses)")
    print("2. Live Demo (actual voice recording)")
    
    choice = input("\nEnter choice (1 or 2): ").strip()
    
    if choice == "1":
        demo.run_scripted_demo()
    elif choice == "2":
        demo.run_live_demo()
    else:
        print("Invalid choice. Running scripted demo...")
        demo.run_scripted_demo()

if __name__ == "__main__":
    main()
