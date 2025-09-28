"""
Quick Demo for 5Senses - Works without TTS API keys
This demonstrates the core functionality for your video demo
"""

from voice_ai import VoiceAI
import time

def quick_demo():
    """Run a quick demo that works without TTS"""
    print("🚀 5Senses Quick Demo - Startup Sprint 2025")
    print("=" * 60)
    print("This demo shows the core functionality without TTS")
    print("(TTS requires API keys - see setup instructions)")
    print()
    
    # Initialize AI
    ai = VoiceAI()
    
    # Demo queries
    demo_queries = [
        "What events are happening today at Virginia Tech?",
        "What are the Disability Resource Center hours?",
        "Tell me about basketball games"
    ]
    
    print("📋 Demo Queries:")
    for i, query in enumerate(demo_queries, 1):
        print(f"   {i}. {query}")
    print()
    
    print("🎬 Simulating voice interaction...")
    print("=" * 60)
    
    for i, query in enumerate(demo_queries, 1):
        print(f"\n🎤 Query {i}: '{query}'")
        print("⏳ Processing...")
        time.sleep(1)  # Simulate processing time
        
        # Get AI response
        response = ai.query_events(query)
        print(f"🤖 AI Response: '{response}'")
        
        if i < len(demo_queries):
            print("-" * 60)
            input("Press Enter for next demo...")
    
    print("\n" + "=" * 60)
    print("🎉 Demo Complete!")
    print("\nTo add voice functionality:")
    print("1. Get Azure Speech API key: https://portal.azure.com")
    print("2. Create .env file with your API key")
    print("3. Run: python demo_script.py")
    print("\nFor video recording, use this scripted demo for consistency!")

if __name__ == "__main__":
    quick_demo()
