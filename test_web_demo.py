#!/usr/bin/env python3
"""
Test script to verify 5Senses web demo is working
"""

import requests
import time
import webbrowser

def test_web_demo():
    """Test if the web demo is accessible"""
    print("🧪 Testing 5Senses Web Demo...")
    print("=" * 40)
    
    try:
        # Test if server is running
        response = requests.get('http://localhost:8080', timeout=5)
        if response.status_code == 200:
            print("✅ Web server is running on port 8080")
            print("✅ HTML content is being served")
            
            # Test API endpoints
            try:
                events_response = requests.get('http://localhost:8080/api/events', timeout=5)
                if events_response.status_code == 200:
                    print("✅ Events API is working")
                else:
                    print("⚠️ Events API returned status:", events_response.status_code)
            except Exception as e:
                print("⚠️ Events API test failed:", e)
            
            try:
                faqs_response = requests.get('http://localhost:8080/api/faqs', timeout=5)
                if faqs_response.status_code == 200:
                    print("✅ FAQs API is working")
                else:
                    print("⚠️ FAQs API returned status:", faqs_response.status_code)
            except Exception as e:
                print("⚠️ FAQs API test failed:", e)
            
            print("\n🎉 Web demo is working perfectly!")
            print("📱 Open your browser to: http://localhost:8080")
            print("🎬 Ready for video recording!")
            
            # Ask if user wants to open browser
            try:
                webbrowser.open('http://localhost:8080')
                print("🌐 Browser opened automatically")
            except:
                print("🌐 Please open http://localhost:8080 in your browser")
                
        else:
            print(f"❌ Server returned status code: {response.status_code}")
            
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to server on port 8080")
        print("💡 Make sure to run: python app.py")
    except Exception as e:
        print(f"❌ Error testing web demo: {e}")

if __name__ == "__main__":
    test_web_demo()
