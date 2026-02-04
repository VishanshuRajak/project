"""
Voice-Activated Personal Assistant
A sophisticated personal assistant with voice commands for reminders, weather, and news.
"""

import speech_recognition as sr
import pyttsx3
import datetime
import requests
import json
from typing import Optional, Dict, Any
import threading
import time

class VoiceAssistant:
    """Main voice assistant class handling all interactions."""
    
    def __init__(self):
        """Initialize the voice assistant with necessary components."""
        self.recognizer = sr.Recognizer()
        self.engine = pyttsx3.init()
        self.reminders = []
        
        # Configure TTS engine
        self.engine.setProperty('rate', 175)
        self.engine.setProperty('volume', 0.9)
        
        # API keys (users need to add their own)
        self.weather_api_key = "YOUR_OPENWEATHER_API_KEY"
        self.news_api_key = "YOUR_NEWSAPI_KEY"
        
        print("Voice Assistant initialized successfully!")
    
    def speak(self, text: str) -> None:
        """Convert text to speech."""
        print(f"Assistant: {text}")
        self.engine.say(text)
        self.engine.runAndWait()
    
    def listen(self) -> Optional[str]:
        """Listen to user's voice command and convert to text."""
        with sr.Microphone() as source:
            print("\nListening...")
            self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
            
            try:
                audio = self.recognizer.listen(source, timeout=5)
                print("Processing...")
                
                # Using Google's speech recognition
                command = self.recognizer.recognize_google(audio)
                print(f"You said: {command}")
                return command.lower()
                
            except sr.WaitTimeoutError:
                self.speak("I didn't hear anything. Please try again.")
                return None
            except sr.UnknownValueError:
                self.speak("Sorry, I couldn't understand that.")
                return None
            except sr.RequestError:
                self.speak("Sorry, there's an issue with the speech service.")
                return None
    
    def get_weather(self, city: str = "Mumbai") -> str:
        """Fetch current weather information."""
        try:
            url = f"http://api.openweathermap.org/data/2.5/weather"
            params = {
                'q': city,
                'appid': self.weather_api_key,
                'units': 'metric'
            }
            
            response = requests.get(url, params=params, timeout=5)
            data = response.json()
            
            if response.status_code == 200:
                temp = data['main']['temp']
                description = data['weather'][0]['description']
                humidity = data['main']['humidity']
                
                weather_report = (
                    f"The weather in {city} is {description}. "
                    f"Temperature is {temp} degrees Celsius with {humidity}% humidity."
                )
                return weather_report
            else:
                return "Sorry, I couldn't fetch the weather information."
                
        except requests.exceptions.RequestException:
            return "Weather service is currently unavailable."
    
    def get_news(self, category: str = "general") -> str:
        """Fetch latest news headlines."""
        try:
            url = "https://newsapi.org/v2/top-headlines"
            params = {
                'country': 'in',
                'category': category,
                'apiKey': self.news_api_key,
                'pageSize': 3
            }
            
            response = requests.get(url, params=params, timeout=5)
            data = response.json()
            
            if response.status_code == 200 and data['articles']:
                headlines = "Here are the top news headlines: "
                for idx, article in enumerate(data['articles'], 1):
                    headlines += f"{idx}. {article['title']}. "
                return headlines
            else:
                return "Sorry, I couldn't fetch the news."
                
        except requests.exceptions.RequestException:
            return "News service is currently unavailable."
    
    def set_reminder(self, reminder_text: str, minutes: int) -> None:
        """Set a timed reminder."""
        def remind():
            time.sleep(minutes * 60)
            self.speak(f"Reminder: {reminder_text}")
        
        reminder_thread = threading.Thread(target=remind, daemon=True)
        reminder_thread.start()
        
        self.reminders.append({
            'text': reminder_text,
            'time': datetime.datetime.now() + datetime.timedelta(minutes=minutes)
        })
        
        self.speak(f"Reminder set for {minutes} minutes from now.")
    
    def get_time(self) -> str:
        """Get current time."""
        now = datetime.datetime.now()
        time_str = now.strftime("%I:%M %p")
        return f"The current time is {time_str}"
    
    def get_date(self) -> str:
        """Get current date."""
        now = datetime.datetime.now()
        date_str = now.strftime("%A, %B %d, %Y")
        return f"Today is {date_str}"
    
    def process_command(self, command: str) -> bool:
        """Process voice commands and execute appropriate actions."""
        if not command:
            return True
        
        # Greeting
        if any(word in command for word in ['hello', 'hi', 'hey']):
            self.speak("Hello! How can I help you today?")
        
        # Time
        elif 'time' in command:
            self.speak(self.get_time())
        
        # Date
        elif 'date' in command or 'today' in command:
            self.speak(self.get_date())
        
        # Weather
        elif 'weather' in command:
            city = "Mumbai"  # Default city
            # Extract city name if mentioned
            words = command.split()
            if 'in' in words:
                city_index = words.index('in') + 1
                if city_index < len(words):
                    city = words[city_index]
            
            weather_info = self.get_weather(city)
            self.speak(weather_info)
        
        # News
        elif 'news' in command:
            category = 'general'
            if 'technology' in command or 'tech' in command:
                category = 'technology'
            elif 'sports' in command:
                category = 'sports'
            elif 'business' in command:
                category = 'business'
            
            news = self.get_news(category)
            self.speak(news)
        
        # Reminder
        elif 'remind' in command or 'reminder' in command:
            self.speak("What should I remind you about?")
            reminder_text = self.listen()
            
            if reminder_text:
                self.speak("In how many minutes?")
                minutes_str = self.listen()
                
                try:
                    # Extract number from speech
                    minutes = int(''.join(filter(str.isdigit, minutes_str)))
                    self.set_reminder(reminder_text, minutes)
                except (ValueError, TypeError):
                    self.speak("Sorry, I couldn't understand the time.")
        
        # Exit commands
        elif any(word in command for word in ['exit', 'quit', 'stop', 'goodbye', 'bye']):
            self.speak("Goodbye! Have a great day!")
            return False
        
        # Help
        elif 'help' in command or 'what can you do' in command:
            help_text = (
                "I can help you with: checking the time and date, "
                "getting weather information, reading the latest news, "
                "setting reminders, and more. Just ask me!"
            )
            self.speak(help_text)
        
        # Unknown command
        else:
            self.speak("I'm not sure how to help with that. Try asking for help to see what I can do.")
        
        return True
    
    def run(self) -> None:
        """Main loop for the voice assistant."""
        self.speak("Voice assistant activated. How can I help you?")
        
        while True:
            command = self.listen()
            
            if not self.process_command(command):
                break
            
            time.sleep(0.5)


def main():
    """Initialize and run the voice assistant."""
    print("=" * 60)
    print("VOICE-ACTIVATED PERSONAL ASSISTANT")
    print("=" * 60)
    print("\nNote: Make sure you have a working microphone.")
    print("Say 'help' to see available commands.")
    print("Say 'exit' or 'quit' to stop the assistant.\n")
    
    assistant = VoiceAssistant()
    
    try:
        assistant.run()
    except KeyboardInterrupt:
        print("\n\nAssistant stopped by user.")
    except Exception as e:
        print(f"\nAn error occurred: {e}")


if __name__ == "__main__":
    main()
