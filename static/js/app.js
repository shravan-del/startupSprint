// 5Senses Web App - Interactive Demo

class FiveSensesDemo {
    constructor() {
        this.demoActive = false;
        this.currentQuery = 0;
        this.demoQueries = [
            {
                text: "What events are happening today at Virginia Tech?",
                response: "There are 2 events: Startup Sprint Kickoff at 10:00 AM in GLC Auditorium, and Basketball Game vs Duke at 7:00 PM in Cassell Coliseum.",
                accessibility: "Both events have wheelchair accessible seating and ASL interpreters available."
            },
            {
                text: "What are the Disability Resource Center hours?",
                response: "The Disability Resource Center is open Monday through Friday from 8 AM to 5 PM. They're located in the Student Services Building, Room 230.",
                accessibility: "Fully accessible with quiet rooms and assistive technology available."
            },
            {
                text: "Tell me about basketball games",
                response: "There is 1 event: Basketball Game vs Duke at 7:00 PM in Cassell Coliseum.",
                accessibility: "Wheelchair accessible seating available on all levels."
            }
        ];
        
        this.init();
    }

    init() {
        this.bindEvents();
        this.loadData();
        this.updateStats();
    }

    bindEvents() {
        document.getElementById('startDemo').addEventListener('click', () => this.startDemo());
        document.getElementById('stopDemo').addEventListener('click', () => this.stopDemo());
    }

    async loadData() {
        try {
            // Load events
            const eventsResponse = await fetch('/api/events');
            const eventsData = await eventsResponse.json();
            this.displayEvents(eventsData.events);

            // Load FAQs
            const faqsResponse = await fetch('/api/faqs');
            const faqsData = await faqsResponse.json();
            this.displayServices(faqsData.faqs);

        } catch (error) {
            console.error('Error loading data:', error);
        }
    }

    async startDemo() {
        this.demoActive = true;
        this.currentQuery = 0;
        
        // Update UI
        document.getElementById('startDemo').disabled = true;
        document.getElementById('stopDemo').disabled = false;
        document.getElementById('voiceStatus').textContent = 'Demo in progress...';
        
        // Clear conversation
        document.getElementById('conversationContent').innerHTML = '';
        
        // Start demo sequence
        this.runDemoSequence();
    }

    stopDemo() {
        this.demoActive = false;
        
        // Update UI
        document.getElementById('startDemo').disabled = false;
        document.getElementById('stopDemo').disabled = true;
        document.getElementById('voiceStatus').textContent = 'Demo stopped';
        
        // Reset progress
        document.getElementById('progressFill').style.width = '0%';
        document.getElementById('progressText').textContent = '0/3';
    }

    async runDemoSequence() {
        for (let i = 0; i < this.demoQueries.length; i++) {
            if (!this.demoActive) break;
            
            this.currentQuery = i;
            const query = this.demoQueries[i];
            
            // Update progress
            const progress = ((i + 1) / this.demoQueries.length) * 100;
            document.getElementById('progressFill').style.width = progress + '%';
            document.getElementById('progressText').textContent = `${i + 1}/${this.demoQueries.length}`;
            
            // Show user query
            this.addMessage(query.text, 'user');
            
            // Simulate AI processing
            this.setVoiceStatus('Processing...');
            await this.sleep(1500);
            
            // Show AI response
            this.addMessage(query.response, 'ai', query.accessibility);
            
            // Update stats
            this.updateQueryCount();
            
            // Wait before next query
            if (i < this.demoQueries.length - 1) {
                await this.sleep(2000);
            }
        }
        
        // Demo complete
        this.setVoiceStatus('Demo complete!');
        this.addMessage('Demo completed successfully! 5Senses is ready to help students discover campus life.', 'ai');
    }

    addMessage(text, sender, accessibility = null) {
        const conversationContent = document.getElementById('conversationContent');
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${sender}-message`;
        
        const avatar = sender === 'user' ? 'fas fa-user' : 'fas fa-robot';
        const avatarBg = sender === 'user' ? '#667eea' : '#4CAF50';
        
        messageDiv.innerHTML = `
            <div class="message-avatar" style="background: ${avatarBg}">
                <i class="${avatar}"></i>
            </div>
            <div class="message-content">
                <p>${text}</p>
                ${accessibility ? `<div class="accessibility-info">♿ ${accessibility}</div>` : ''}
            </div>
        `;
        
        conversationContent.appendChild(messageDiv);
        conversationContent.scrollTop = conversationContent.scrollHeight;
    }

    setVoiceStatus(status) {
        document.getElementById('voiceStatus').textContent = status;
    }

    displayEvents(events) {
        const eventsList = document.getElementById('eventsList');
        eventsList.innerHTML = '';
        
        events.slice(0, 3).forEach(event => {
            const eventDiv = document.createElement('div');
            eventDiv.className = 'event-item';
            eventDiv.innerHTML = `
                <div class="event-name">${event.name}</div>
                <div class="event-time">${event.time}</div>
                <div class="event-location">📍 ${event.location}</div>
            `;
            eventsList.appendChild(eventDiv);
        });
    }

    displayServices(faqs) {
        const servicesList = document.getElementById('servicesList');
        servicesList.innerHTML = '';
        
        faqs.forEach(faq => {
            const serviceDiv = document.createElement('div');
            serviceDiv.className = 'service-item';
            serviceDiv.innerHTML = `
                <div class="service-name">${faq.question}</div>
                <div class="service-hours">${faq.answer}</div>
            `;
            servicesList.appendChild(serviceDiv);
        });
    }

    async updateStats() {
        try {
            const response = await fetch('/api/stats');
            const stats = await response.json();
            
            document.getElementById('totalEvents').textContent = stats.total_events;
            document.getElementById('totalFAQs').textContent = stats.total_faqs;
            document.getElementById('queriesProcessed').textContent = stats.queries_processed;
        } catch (error) {
            console.error('Error updating stats:', error);
        }
    }

    updateQueryCount() {
        const current = parseInt(document.getElementById('queriesProcessed').textContent);
        document.getElementById('queriesProcessed').textContent = current + 1;
    }

    sleep(ms) {
        return new Promise(resolve => setTimeout(resolve, ms));
    }
}

// Initialize the demo when page loads
document.addEventListener('DOMContentLoaded', () => {
    new FiveSensesDemo();
});

// Add some visual flair
document.addEventListener('DOMContentLoaded', () => {
    // Animate waves on page load
    const waves = document.querySelectorAll('.wave');
    waves.forEach((wave, index) => {
        wave.style.animationDelay = `${index * 0.2}s`;
    });
    
    // Add hover effects to cards
    const cards = document.querySelectorAll('.card');
    cards.forEach(card => {
        card.addEventListener('mouseenter', () => {
            card.style.transform = 'translateY(-5px)';
            card.style.boxShadow = '0 10px 30px rgba(0, 0, 0, 0.2)';
        });
        
        card.addEventListener('mouseleave', () => {
            card.style.transform = 'translateY(0)';
            card.style.boxShadow = '0 5px 20px rgba(0, 0, 0, 0.1)';
        });
    });
});
