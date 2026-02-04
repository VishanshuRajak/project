"""
Google Gemini AI Assistant with Memory and Real-time Search
Advanced chatbot with conversation history and live data retrieval.
"""

import google.generativeai as genai
from googlesearch import search as google_search
import datetime
import json
import os
from typing import List, Dict, Optional
import requests
from bs4 import BeautifulSoup


class GeminiAssistant:
    """Google Gemini AI Assistant with enhanced capabilities."""
    
    def __init__(self, api_key: str):
        """
        Initialize the Gemini assistant.
        
        Args:
            api_key: Google Gemini API key
        """
        genai.configure(api_key=api_key)
        
        # Configure the model
        self.model = genai.GenerativeModel('gemini-pro')
        
        # Conversation history
        self.conversation_history: List[Dict[str, str]] = []
        
        # Settings
        self.max_history = 20  # Maximum messages to keep in memory
        
        print("✓ Gemini Assistant initialized successfully!")
    
    def add_to_history(self, role: str, content: str) -> None:
        """Add message to conversation history."""
        self.conversation_history.append({
            'role': role,
            'content': content,
            'timestamp': datetime.datetime.now().isoformat()
        })
        
        # Keep only recent messages
        if len(self.conversation_history) > self.max_history:
            self.conversation_history = self.conversation_history[-self.max_history:]
    
    def get_context(self) -> str:
        """Build context from conversation history."""
        if not self.conversation_history:
            return ""
        
        context = "Previous conversation:\n"
        for msg in self.conversation_history[-10:]:  # Last 10 messages
            role = "User" if msg['role'] == 'user' else "Assistant"
            context += f"{role}: {msg['content']}\n"
        
        return context + "\n"
    
    def search_web(self, query: str, num_results: int = 5) -> List[Dict[str, str]]:
        """
        Search the web for real-time information.
        
        Args:
            query: Search query
            num_results: Number of results to fetch
            
        Returns:
            List of search results with title and URL
        """
        try:
            print(f"🔍 Searching the web for: {query}")
            results = []
            
            for url in google_search(query, num_results=num_results, lang='en'):
                try:
                    # Fetch page title
                    response = requests.get(url, timeout=3)
                    soup = BeautifulSoup(response.content, 'html.parser')
                    title = soup.title.string if soup.title else "No title"
                    
                    results.append({
                        'title': title.strip(),
                        'url': url
                    })
                except Exception:
                    results.append({
                        'title': 'Unable to fetch title',
                        'url': url
                    })
            
            return results
        
        except Exception as e:
            print(f"Search error: {e}")
            return []
    
    def get_bitcoin_price(self) -> Optional[str]:
        """Fetch current Bitcoin price."""
        try:
            url = "https://api.coindesk.com/v1/bpi/currentprice/BTC.json"
            response = requests.get(url, timeout=5)
            data = response.json()
            
            price_usd = data['bpi']['USD']['rate']
            updated = data['time']['updated']
            
            return f"Current Bitcoin price: ${price_usd} (Updated: {updated})"
        
        except Exception as e:
            return f"Unable to fetch Bitcoin price: {e}"
    
    def get_weather(self, city: str = "Mumbai") -> Optional[str]:
        """Fetch current weather information."""
        try:
            # Using wttr.in - no API key required
            url = f"https://wttr.in/{city}?format=j1"
            response = requests.get(url, timeout=5)
            data = response.json()
            
            current = data['current_condition'][0]
            temp_c = current['temp_C']
            feels_like = current['FeelsLikeC']
            weather_desc = current['weatherDesc'][0]['value']
            humidity = current['humidity']
            
            return (
                f"Weather in {city}: {weather_desc}, "
                f"Temperature: {temp_c}°C (Feels like {feels_like}°C), "
                f"Humidity: {humidity}%"
            )
        
        except Exception as e:
            return f"Unable to fetch weather: {e}"
    
    def detect_real_time_query(self, query: str) -> Optional[str]:
        """
        Detect if query requires real-time data and fetch it.
        
        Args:
            query: User query
            
        Returns:
            Real-time data if applicable, None otherwise
        """
        query_lower = query.lower()
        
        # Bitcoin price query
        if any(word in query_lower for word in ['bitcoin', 'btc', 'crypto price']):
            if 'price' in query_lower or 'current' in query_lower:
                return self.get_bitcoin_price()
        
        # Weather query
        if 'weather' in query_lower:
            # Try to extract city name
            city = "Mumbai"
            words = query.split()
            if 'in' in words:
                city_index = words.index('in') + 1
                if city_index < len(words):
                    city = words[city_index].strip('?.,')
            
            return self.get_weather(city)
        
        # General real-time queries
        real_time_keywords = [
            'current', 'latest', 'now', 'today', 'recent',
            'stock price', 'exchange rate', 'news'
        ]
        
        if any(keyword in query_lower for keyword in real_time_keywords):
            # Perform web search
            results = self.search_web(query, num_results=3)
            
            if results:
                search_summary = "Here's what I found:\n\n"
                for idx, result in enumerate(results, 1):
                    search_summary += f"{idx}. {result['title']}\n   {result['url']}\n\n"
                
                return search_summary
        
        return None
    
    def chat(self, user_message: str) -> str:
        """
        Send message to Gemini and get response.
        
        Args:
            user_message: User's message
            
        Returns:
            Gemini's response
        """
        try:
            # Add user message to history
            self.add_to_history('user', user_message)
            
            # Check for real-time data needs
            real_time_data = self.detect_real_time_query(user_message)
            
            # Build prompt with context
            context = self.get_context()
            
            if real_time_data:
                prompt = f"{context}\nReal-time data:\n{real_time_data}\n\nUser: {user_message}\n\nAssistant:"
            else:
                prompt = f"{context}User: {user_message}\n\nAssistant:"
            
            # Generate response
            response = self.model.generate_content(prompt)
            assistant_response = response.text
            
            # Add assistant response to history
            self.add_to_history('assistant', assistant_response)
            
            return assistant_response
        
        except Exception as e:
            error_msg = f"Error: {str(e)}"
            print(error_msg)
            return error_msg
    
    def clear_history(self) -> None:
        """Clear conversation history."""
        self.conversation_history.clear()
        print("✓ Conversation history cleared.")
    
    def save_history(self, filename: str = "conversation_history.json") -> None:
        """Save conversation history to file."""
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(self.conversation_history, f, indent=2, ensure_ascii=False)
            print(f"✓ History saved to {filename}")
        except Exception as e:
            print(f"Error saving history: {e}")
    
    def load_history(self, filename: str = "conversation_history.json") -> None:
        """Load conversation history from file."""
        try:
            if os.path.exists(filename):
                with open(filename, 'r', encoding='utf-8') as f:
                    self.conversation_history = json.load(f)
                print(f"✓ History loaded from {filename}")
            else:
                print(f"No history file found: {filename}")
        except Exception as e:
            print(f"Error loading history: {e}")
    
    def show_history(self) -> None:
        """Display conversation history."""
        if not self.conversation_history:
            print("\nNo conversation history yet.")
            return
        
        print("\n" + "=" * 60)
        print("CONVERSATION HISTORY")
        print("=" * 60)
        
        for idx, msg in enumerate(self.conversation_history, 1):
            role = "You" if msg['role'] == 'user' else "Gemini"
            timestamp = msg['timestamp'].split('T')[1].split('.')[0]
            
            print(f"\n[{idx}] {role} ({timestamp}):")
            print(f"{msg['content'][:200]}{'...' if len(msg['content']) > 200 else ''}")
        
        print("\n" + "=" * 60)


def main():
    """Main function to run the Gemini assistant."""
    print("\n" + "=" * 60)
    print("GOOGLE GEMINI AI ASSISTANT")
    print("Enhanced with Memory & Real-time Search")
    print("=" * 60)
    
    # Get API key
    api_key = input("\nEnter your Google Gemini API key: ").strip()
    
    if not api_key:
        print("Error: API key is required!")
        print("Get your API key from: https://makersuite.google.com/app/apikey")
        return
    
    try:
        # Initialize assistant
        assistant = GeminiAssistant(api_key)
        
        print("\n✓ Assistant is ready!")
        print("\nAvailable commands:")
        print("  - Type your message to chat")
        print("  - 'history' - View conversation history")
        print("  - 'clear' - Clear conversation history")
        print("  - 'save' - Save conversation to file")
        print("  - 'load' - Load conversation from file")
        print("  - 'exit' or 'quit' - Exit the program")
        
        print("\nTry asking about:")
        print("  • Current Bitcoin price")
        print("  • Weather in any city")
        print("  • Latest news or current events")
        print("  • Any question (I remember our conversation!)")
        
        # Main chat loop
        while True:
            print("\n" + "-" * 60)
            user_input = input("\nYou: ").strip()
            
            if not user_input:
                continue
            
            # Handle commands
            if user_input.lower() in ['exit', 'quit', 'bye']:
                print("\n👋 Goodbye! Have a great day!")
                break
            
            elif user_input.lower() == 'history':
                assistant.show_history()
                continue
            
            elif user_input.lower() == 'clear':
                assistant.clear_history()
                continue
            
            elif user_input.lower() == 'save':
                assistant.save_history()
                continue
            
            elif user_input.lower() == 'load':
                assistant.load_history()
                continue
            
            # Regular chat
            print("\nGemini: ", end="", flush=True)
            response = assistant.chat(user_input)
            print(response)
    
    except KeyboardInterrupt:
        print("\n\n👋 Interrupted by user. Goodbye!")
    except Exception as e:
        print(f"\n❌ An error occurred: {e}")


if __name__ == "__main__":
    main()
