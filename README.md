# Intermediate Python Projects Collection
## Four Professional AI-Powered Applications

This collection contains four intermediate-level Python projects that demonstrate modern AI capabilities, web development, and speech processing.

---

## 📋 Projects Overview

### 1. 🎤 Voice-Activated Personal Assistant
A sophisticated voice assistant that responds to spoken commands.

**Features:**
- Voice recognition and text-to-speech
- Set reminders with voice commands
- Check weather in any city
- Get latest news headlines
- Ask for current time and date
- Multi-threaded reminder system

**Usage:**
```bash
python voice_assistant.py
```

**Voice Commands:**
- "Hello" - Greet the assistant
- "What time is it?" - Get current time
- "What's the weather in Mumbai?" - Check weather
- "Tell me the news" - Get headlines
- "Remind me to call John" - Set a reminder
- "Exit" - Close the assistant

**API Keys Needed:**
- OpenWeather API: https://openweathermap.org/api
- NewsAPI: https://newsapi.org/

---

### 2. 📊 Sentiment Analysis Web Application
A beautiful web app that analyzes the emotional tone of text.

**Features:**
- Real-time sentiment analysis
- Polarity scoring (-1 to +1)
- Subjectivity measurement (0 to 1)
- Visual progress bars and indicators
- Analysis history tracking
- Clean, modern UI with animations

**Usage:**
```bash
python sentiment_analyzer.py
```
Then open your browser to: `http://localhost:5000`

**What it analyzes:**
- Positive/Negative/Neutral classification
- Intensity levels (Strong, Moderate, Mild)
- Subjectivity vs Objectivity
- Word count and detailed descriptions

**No API keys needed!**

---

### 3. 🤖 Google Gemini AI Assistant
Advanced chatbot with memory and real-time information retrieval.

**Features:**
- Conversation history (remembers context)
- Real-time web search integration
- Bitcoin price checker
- Weather information
- Multi-turn conversations
- Save/load conversation history
- Automatic language translation

**Usage:**
```bash
python gemini_assistant.py
```

**Commands:**
- Type naturally to chat
- `history` - View conversation
- `clear` - Clear memory
- `save` - Save conversation
- `load` - Load previous chat
- `exit` - Quit

**Try asking:**
- "What's the current Bitcoin price?"
- "What's the weather in Tokyo?"
- "Tell me about recent AI developments"
- "Remember, I like spicy food" (it will remember!)

**API Key Needed:**
- Google Gemini API: https://makersuite.google.com/app/apikey

---

### 4. 🎨 Speech to Image Generation
Convert your spoken words into AI-generated images!

**Features:**
- Multi-language speech recognition (12+ languages)
- Automatic translation to English
- AI image generation via Monster API
- Prompt enhancement for better results
- Progress tracking and status updates
- Saves images locally

**Supported Languages:**
- English, Hindi, Spanish, French, German
- Italian, Japanese, Korean, Chinese
- Arabic, Portuguese, Russian

**Usage:**
```bash
python speech_to_image.py
```

**How it works:**
1. Select your language (or use English by default)
2. Speak your image description
3. System translates and enhances prompt
4. AI generates your image
5. Image is saved to `generated_images/` folder

**Example prompts:**
- "A sunset over mountains"
- "एक सुंदर बगीचा" (A beautiful garden in Hindi)
- "Un chat mignon" (A cute cat in French)

**API Key Needed:**
- Monster API: https://monsterapi.ai/

---

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)
- Microphone (for voice features)
- Internet connection

### Step 1: Clone or Download
Download all project files to a folder on your computer.

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

**Note:** For voice features, you may need to install PyAudio separately:

**Windows:**
```bash
pip install pipwin
pipwin install pyaudio
```

**macOS:**
```bash
brew install portaudio
pip install pyaudio
```

**Linux:**
```bash
sudo apt-get install python3-pyaudio
pip install pyaudio
```

### Step 3: Get API Keys

**For Voice Assistant:**
1. OpenWeather API: https://openweathermap.org/api
2. NewsAPI: https://newsapi.org/
3. Add keys to `voice_assistant.py` (lines 17-18)

**For Gemini Assistant:**
1. Get API key: https://makersuite.google.com/app/apikey
2. Enter when prompted when running the script

**For Speech to Image:**
1. Get API key: https://monsterapi.ai/
2. Enter when prompted when running the script

---

## 📁 Project Structure

```
intermediate-projects/
├── voice_assistant.py          # Voice-activated assistant
├── sentiment_analyzer.py       # Sentiment analysis web app
├── gemini_assistant.py         # Gemini AI chatbot
├── speech_to_image.py          # Speech-to-image generator
├── requirements.txt            # Python dependencies
├── README.md                   # This file
├── templates/                  # Auto-created by sentiment_analyzer.py
│   └── index.html             # Web app HTML
└── generated_images/           # Auto-created by speech_to_image.py
    └── (your generated images)
```

---

## 💡 Tips & Best Practices

### Voice Assistant
- Speak clearly and at a normal pace
- Ensure your microphone is working
- Use specific city names for weather
- Reminder format: "remind me to [task]" then specify minutes

### Sentiment Analyzer
- Works best with complete sentences
- Try different types of text (reviews, tweets, emails)
- The longer the text, the more accurate the analysis
- Use "Ctrl+Enter" for new lines in the text box

### Gemini Assistant
- The AI remembers your conversation context
- Be specific with real-time queries
- Use 'clear' if you want to start a fresh conversation
- Save important conversations before exiting

### Speech to Image
- Speak descriptive phrases (not just single words)
- Be specific about what you want to see
- Generation takes 30-60 seconds typically
- High-quality images are saved as PNG files

---

## 🛠 Troubleshooting

### "No module named 'xxx'"
- Run: `pip install -r requirements.txt`

### Microphone not working
- Check system microphone permissions
- Ensure microphone is set as default device
- Try: `python -m speech_recognition`

### API errors
- Verify your API keys are correct
- Check if you have API credits/quota
- Ensure stable internet connection

### Flask port already in use
- Change port in `sentiment_analyzer.py` (line 258)
- Or stop the process using port 5000

---

## 🎯 Learning Objectives

These projects teach:
- **Speech Processing:** Recognition and synthesis
- **Web Development:** Flask, HTML, CSS, JavaScript
- **API Integration:** RESTful APIs, authentication
- **AI/ML:** Sentiment analysis, generative AI
- **Asynchronous Programming:** Threading, callbacks
- **Data Management:** JSON, file I/O, state management

---

## 🔐 Security Notes

- **Never commit API keys to version control**
- Keep `requirements.txt` updated
- Use environment variables for production
- Validate all user inputs
- Use HTTPS in production environments

---

## 📝 License

These projects are educational and free to use, modify, and distribute.

---

## 🤝 Contributing

Feel free to:
- Report bugs or issues
- Suggest new features
- Improve documentation
- Share your modifications

---

## 📧 Support

If you encounter issues:
1. Check the troubleshooting section
2. Verify all dependencies are installed
3. Ensure API keys are valid
4. Check Python version compatibility

---

## 🌟 What's Next?

Try extending these projects:
- Add database support to voice assistant
- Create mobile app version of sentiment analyzer
- Add image generation to Gemini assistant
- Support video generation in speech-to-image

---

## 🏆 Acknowledgments

Built with:
- Google Speech Recognition
- TextBlob NLP library
- Google Gemini AI
- Monster API
- Flask web framework
- Beautiful Soup
- And many other amazing open-source tools!

---

**Made with ❤️ for learning and innovation**

*Remember: These are intermediate projects. Don't hesitate to experiment, break things, and learn from errors!*
