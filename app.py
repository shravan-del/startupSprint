"""
5Senses Web UI - Captivating Interface for Demo
A modern web interface showing voice AI in action
"""

from flask import Flask, render_template, request, jsonify, session
import json
import time
import threading
from voice_ai import VoiceAI
import os
import uuid

app = Flask(__name__)
app.secret_key = '5senses_demo_2025'

# Initialize Voice AI
ai = VoiceAI()

# Demo data for UI
DEMO_QUERIES = [
    {
        "id": 1,
        "text": "What events are happening today at Virginia Tech?",
        "response": "There are 2 events: Startup Sprint Kickoff at 10:00 AM in GLC Auditorium, and Basketball Game vs Duke at 7:00 PM in Cassell Coliseum.",
        "accessibility": "Both events have wheelchair accessible seating and ASL interpreters available."
    },
    {
        "id": 2,
        "text": "What are the Disability Resource Center hours?",
        "response": "The Disability Resource Center is open Monday through Friday from 8 AM to 5 PM. They're located in the Student Services Building, Room 230.",
        "accessibility": "Fully accessible with quiet rooms and assistive technology available."
    },
    {
        "id": 3,
        "text": "Tell me about basketball games",
        "response": "There is 1 event: Basketball Game vs Duke at 7:00 PM in Cassell Coliseum.",
        "accessibility": "Wheelchair accessible seating available on all levels."
    }
]

@app.route('/')
def index():
    """Main demo page"""
    return render_template('index.html')

@app.route('/api/demo/start', methods=['POST'])
def start_demo():
    """Start the demo sequence"""
    session['demo_active'] = True
    session['current_query'] = 0
    return jsonify({'status': 'started', 'message': 'Demo started successfully'})

@app.route('/api/demo/next', methods=['POST'])
def next_demo():
    """Get next demo query"""
    if not session.get('demo_active'):
        return jsonify({'error': 'Demo not started'})
    
    current = session.get('current_query', 0)
    if current >= len(DEMO_QUERIES):
        session['demo_active'] = False
        return jsonify({'status': 'complete', 'message': 'Demo completed'})
    
    query = DEMO_QUERIES[current]
    session['current_query'] = current + 1
    
    return jsonify({
        'status': 'next',
        'query': query,
        'progress': f"{current + 1}/{len(DEMO_QUERIES)}"
    })

@app.route('/api/demo/process', methods=['POST'])
def process_query():
    """Process a query and return response"""
    data = request.json
    query_text = data.get('query', '')
    
    # Get AI response
    response = ai.query_events(query_text)
    
    return jsonify({
        'status': 'success',
        'query': query_text,
        'response': response,
        'timestamp': time.time()
    })

@app.route('/api/events')
def get_events():
    """Get all events for the dashboard"""
    events = ai.events_data.get('events', [])
    return jsonify({'events': events})

@app.route('/api/faqs')
def get_faqs():
    """Get all FAQs"""
    faqs = ai.events_data.get('faqs', [])
    return jsonify({'faqs': faqs})

@app.route('/api/stats')
def get_stats():
    """Get demo statistics"""
    return jsonify({
        'total_events': len(ai.events_data.get('events', [])),
        'total_faqs': len(ai.events_data.get('faqs', [])),
        'cache_hits': 0,  # Would be real in production
        'queries_processed': session.get('queries_processed', 0)
    })

if __name__ == '__main__':
    print("🚀 Starting 5Senses Web Demo...")
    print("📱 Open your browser to: http://localhost:8080")
    print("🎬 Perfect for video recording!")
    app.run(debug=True, host='0.0.0.0', port=8080)
