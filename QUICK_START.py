"""
QUICK START GUIDE
=================

This guide will help you get started with each project in under 5 minutes!

🚀 FASTEST PATH TO GET STARTED:

1. INSTALL DEPENDENCIES
   Open terminal/command prompt in project folder and run:
   
   pip install -r requirements.txt

2. CHOOSE YOUR PROJECT

   Option A: Sentiment Analyzer (Easiest - No API keys needed!)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
   python sentiment_analyzer.py
   
   Then open browser to: http://localhost:5000
   Type any text and click "Analyze Sentiment"
   
   ✓ Works immediately - no setup required!

   Option B: Voice Assistant (Needs API keys)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
   1. Get free API keys:
      - Weather: https://openweathermap.org/api
      - News: https://newsapi.org/
   
   2. Open voice_assistant.py in text editor
   
   3. Replace lines 17-18:
      self.weather_api_key = "YOUR_KEY_HERE"
      self.news_api_key = "YOUR_KEY_HERE"
   
   4. Run: python voice_assistant.py
   
   5. Say: "Hello", "What time is it?", "Exit"

   Option C: Gemini AI Assistant (Need Google API key)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
   1. Get API key: https://makersuite.google.com/app/apikey
   
   2. Run: python gemini_assistant.py
   
   3. Paste your API key when prompted
   
   4. Try: "What's the Bitcoin price?"

   Option D: Speech to Image (Need Monster API key)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
   1. Get API key: https://monsterapi.ai/
   
   2. Run: python speech_to_image.py
   
   3. Enter API key when prompted
   
   4. Select language (or press Enter for English)
   
   5. Speak your image description
   
   6. Wait ~30 seconds for image generation

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

⚠️ COMMON ISSUES & QUICK FIXES:

Issue: "No module named 'speech_recognition'" or similar
Fix: pip install -r requirements.txt

Issue: "PyAudio error" on Windows
Fix: pip install pipwin && pipwin install pyaudio

Issue: "PyAudio error" on macOS
Fix: brew install portaudio && pip install pyaudio

Issue: "PyAudio error" on Linux
Fix: sudo apt-get install python3-pyaudio

Issue: Microphone not working
Fix: 
- Check system settings > privacy > microphone
- Allow Python/Terminal to access microphone
- Make microphone default device

Issue: "Port 5000 already in use" (Flask)
Fix: 
- Close other programs using port 5000
- Or change port in sentiment_analyzer.py line 258

Issue: API returns 401/403 error
Fix:
- Check if API key is correct
- Verify you have API credits
- Check API key hasn't expired

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📚 WANT TO LEARN MORE?

Read the full README.md for:
- Detailed feature descriptions
- Complete API documentation
- Advanced usage examples
- Troubleshooting guides
- Security best practices

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🎯 TESTING CHECKLIST:

For Voice Assistant:
□ Say "Hello" - Should greet you
□ Say "What time is it?" - Should tell time
□ Say "Exit" - Should close gracefully

For Sentiment Analyzer:
□ Type "I love this!" - Should show Positive
□ Type "This is terrible" - Should show Negative
□ Type "The sky is blue" - Should show Neutral

For Gemini Assistant:
□ Ask "Who are you?" - Should introduce itself
□ Ask "Remember: I like pizza" - Should acknowledge
□ Ask "What do I like?" - Should remember pizza
□ Type "exit" - Should say goodbye

For Speech to Image:
□ Speak "A red apple" - Should generate apple image
□ Check generated_images/ folder - Should have PNG file
□ Try different language - Should translate & generate

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

💡 PRO TIPS:

1. Start with Sentiment Analyzer - it's the easiest and needs no API keys!

2. For voice projects, test your microphone first:
   python -m speech_recognition

3. Get free API keys - all services have free tiers

4. Keep API keys secret - never share or commit them

5. If something doesn't work, read the error message carefully

6. Check README.md for detailed documentation

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🎉 You're all set! Choose a project and start building!

"""

if __name__ == "__main__":
    print(__doc__)
