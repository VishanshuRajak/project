"""
Speech to Image Generation
Convert spoken language to images using Monster API.
Supports multiple languages with automatic translation.
"""

import speech_recognition as sr
import requests
import json
import time
import os
from pathlib import Path
from typing import Optional, Tuple
from googletrans import Translator
from PIL import Image
import io


class SpeechToImage:
    """Convert speech to images using AI generation."""
    
    def __init__(self, monster_api_key: str):
        """
        Initialize the speech-to-image system.
        
        Args:
            monster_api_key: Monster API key for image generation
        """
        self.monster_api_key = monster_api_key
        self.recognizer = sr.Recognizer()
        self.translator = Translator()
        
        # Monster API endpoint
        self.api_url = "https://api.monsterapi.ai/v1/generate/txt2img"
        self.status_url = "https://api.monsterapi.ai/v1/status/"
        
        # Supported languages
        self.supported_languages = {
            'en': 'English',
            'hi': 'Hindi',
            'es': 'Spanish',
            'fr': 'French',
            'de': 'German',
            'it': 'Italian',
            'ja': 'Japanese',
            'ko': 'Korean',
            'zh-cn': 'Chinese',
            'ar': 'Arabic',
            'pt': 'Portuguese',
            'ru': 'Russian'
        }
        
        # Create output directory
        self.output_dir = Path("generated_images")
        self.output_dir.mkdir(exist_ok=True)
        
        print("✓ Speech-to-Image system initialized!")
    
    def list_microphones(self) -> None:
        """List available microphones."""
        print("\nAvailable Microphones:")
        for index, name in enumerate(sr.Microphone.list_microphone_names()):
            print(f"  {index}: {name}")
    
    def record_audio(self, language: str = 'en', duration: int = 5) -> Optional[Tuple[str, str]]:
        """
        Record audio and convert to text.
        
        Args:
            language: Language code for recognition
            duration: Maximum recording duration in seconds
            
        Returns:
            Tuple of (recognized text, detected language) or None
        """
        with sr.Microphone() as source:
            print(f"\n🎤 Listening... (speak in {self.supported_languages.get(language, 'English')})")
            print(f"   (Maximum {duration} seconds)")
            
            # Adjust for ambient noise
            self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
            
            try:
                # Record audio
                audio = self.recognizer.listen(source, timeout=duration, phrase_time_limit=duration)
                print("✓ Recording complete. Processing...")
                
                # Recognize speech
                text = self.recognizer.recognize_google(audio, language=language)
                print(f"\n📝 You said: \"{text}\"")
                
                return text, language
            
            except sr.WaitTimeoutError:
                print("❌ Timeout: No speech detected.")
                return None
            except sr.UnknownValueError:
                print("❌ Could not understand audio.")
                return None
            except sr.RequestError as e:
                print(f"❌ Speech recognition error: {e}")
                return None
    
    def translate_to_english(self, text: str, source_lang: str) -> str:
        """
        Translate text to English for better image generation.
        
        Args:
            text: Text to translate
            source_lang: Source language code
            
        Returns:
            Translated text
        """
        if source_lang == 'en':
            return text
        
        try:
            print(f"\n🌐 Translating from {self.supported_languages[source_lang]} to English...")
            translation = self.translator.translate(text, src=source_lang, dest='en')
            translated_text = translation.text
            print(f"   Translation: \"{translated_text}\"")
            return translated_text
        except Exception as e:
            print(f"⚠ Translation error: {e}")
            print("   Using original text...")
            return text
    
    def enhance_prompt(self, prompt: str) -> str:
        """
        Enhance the prompt for better image generation.
        
        Args:
            prompt: Original prompt
            
        Returns:
            Enhanced prompt
        """
        # Add quality enhancers
        enhancements = [
            "high quality",
            "detailed",
            "professional",
            "8k resolution"
        ]
        
        # Check if prompt is very short
        if len(prompt.split()) < 5:
            enhanced = f"{prompt}, {', '.join(enhancements)}"
        else:
            enhanced = prompt
        
        return enhanced
    
    def generate_image(self, prompt: str) -> Optional[str]:
        """
        Generate image using Monster API.
        
        Args:
            prompt: Text description for image
            
        Returns:
            Path to generated image or None
        """
        try:
            print(f"\n🎨 Generating image for: \"{prompt}\"")
            
            # Prepare request payload
            payload = {
                "prompt": prompt,
                "negprompt": "blurry, bad quality, distorted, ugly",
                "samples": 1,
                "steps": 50,
                "aspect_ratio": "square",
                "guidance_scale": 7.5,
                "seed": int(time.time())
            }
            
            headers = {
                "Authorization": f"Bearer {self.monster_api_key}",
                "Content-Type": "application/json"
            }
            
            # Submit generation request
            print("   Submitting request to Monster API...")
            response = requests.post(self.api_url, json=payload, headers=headers)
            
            if response.status_code != 200:
                print(f"❌ API Error: {response.status_code}")
                print(f"   Response: {response.text}")
                return None
            
            result = response.json()
            process_id = result.get("process_id")
            
            if not process_id:
                print("❌ Failed to get process ID")
                return None
            
            print(f"   Process ID: {process_id}")
            print("   Waiting for image generation...")
            
            # Poll for result
            max_attempts = 60  # 5 minutes maximum
            for attempt in range(max_attempts):
                time.sleep(5)  # Wait 5 seconds between checks
                
                status_response = requests.get(
                    f"{self.status_url}{process_id}",
                    headers=headers
                )
                
                if status_response.status_code == 200:
                    status_data = status_response.json()
                    status = status_data.get("status")
                    
                    if status == "COMPLETED":
                        image_url = status_data.get("result", {}).get("output", [None])[0]
                        
                        if image_url:
                            print("✓ Image generated successfully!")
                            return self.download_image(image_url, prompt)
                        else:
                            print("❌ No image URL in response")
                            return None
                    
                    elif status == "FAILED":
                        print("❌ Image generation failed")
                        return None
                    
                    elif status in ["IN_QUEUE", "IN_PROGRESS"]:
                        print(f"   Status: {status} (attempt {attempt + 1}/{max_attempts})")
                    
                else:
                    print(f"⚠ Status check error: {status_response.status_code}")
            
            print("❌ Timeout: Image generation took too long")
            return None
        
        except Exception as e:
            print(f"❌ Error generating image: {e}")
            return None
    
    def download_image(self, url: str, prompt: str) -> Optional[str]:
        """
        Download and save generated image.
        
        Args:
            url: Image URL
            prompt: Original prompt (for filename)
            
        Returns:
            Path to saved image
        """
        try:
            print(f"   Downloading image from: {url}")
            
            response = requests.get(url, timeout=30)
            if response.status_code != 200:
                print(f"❌ Download failed: {response.status_code}")
                return None
            
            # Create filename from prompt
            timestamp = time.strftime("%Y%m%d_%H%M%S")
            safe_prompt = "".join(c if c.isalnum() or c in " -_" else "" for c in prompt)[:50]
            filename = f"{safe_prompt}_{timestamp}.png"
            filepath = self.output_dir / filename
            
            # Save image
            with open(filepath, 'wb') as f:
                f.write(response.content)
            
            print(f"✓ Image saved: {filepath}")
            
            # Display image info
            img = Image.open(filepath)
            print(f"   Size: {img.size[0]}x{img.size[1]} pixels")
            
            return str(filepath)
        
        except Exception as e:
            print(f"❌ Error downloading image: {e}")
            return None
    
    def process_speech_to_image(self, language: str = 'en', enhance: bool = True) -> Optional[str]:
        """
        Complete pipeline: record speech, translate, generate image.
        
        Args:
            language: Language code for speech recognition
            enhance: Whether to enhance the prompt
            
        Returns:
            Path to generated image or None
        """
        # Record and recognize speech
        result = self.record_audio(language)
        if not result:
            return None
        
        text, detected_lang = result
        
        # Translate to English if needed
        if detected_lang != 'en':
            text = self.translate_to_english(text, detected_lang)
        
        # Enhance prompt
        if enhance:
            original_text = text
            text = self.enhance_prompt(text)
            if text != original_text:
                print(f"\n✨ Enhanced prompt: \"{text}\"")
        
        # Generate image
        image_path = self.generate_image(text)
        
        return image_path


def main():
    """Main function to run the speech-to-image system."""
    print("\n" + "=" * 60)
    print("SPEECH TO IMAGE GENERATION")
    print("Multi-language support with Monster API")
    print("=" * 60)
    
    # Get API key
    api_key = input("\nEnter your Monster API key: ").strip()
    
    if not api_key:
        print("\n❌ Error: Monster API key is required!")
        print("Get your API key from: https://monsterapi.ai/")
        return
    
    try:
        # Initialize system
        system = SpeechToImage(api_key)
        
        # Show available microphones
        print("\n" + "=" * 60)
        system.list_microphones()
        
        # Show supported languages
        print("\n" + "=" * 60)
        print("Supported Languages:")
        for code, name in system.supported_languages.items():
            print(f"  {code}: {name}")
        
        print("\n" + "=" * 60)
        print("✓ System ready!")
        print("\nHow it works:")
        print("  1. Select your language")
        print("  2. Speak your image description")
        print("  3. Wait for the AI to generate your image")
        print("\nCommands:")
        print("  - 'exit' or 'quit' - Exit the program")
        
        # Main loop
        while True:
            print("\n" + "=" * 60)
            
            # Get language choice
            lang_input = input("\nEnter language code (default: en) or 'exit': ").strip().lower()
            
            if lang_input in ['exit', 'quit']:
                print("\n👋 Goodbye!")
                break
            
            language = lang_input if lang_input in system.supported_languages else 'en'
            
            print(f"\n🎯 Ready to generate image from {system.supported_languages[language]} speech")
            print("   Press Enter when ready to speak, or 'skip' to change language")
            
            ready = input().strip().lower()
            if ready == 'skip':
                continue
            
            # Process speech to image
            image_path = system.process_speech_to_image(language=language)
            
            if image_path:
                print("\n" + "=" * 60)
                print("🎉 SUCCESS!")
                print(f"   Your image has been saved to: {image_path}")
                print("=" * 60)
                
                # Ask if user wants to generate another
                again = input("\nGenerate another image? (yes/no): ").strip().lower()
                if again not in ['yes', 'y']:
                    print("\n👋 Thank you for using Speech to Image!")
                    break
            else:
                print("\n⚠ Image generation failed. Please try again.")
    
    except KeyboardInterrupt:
        print("\n\n👋 Interrupted by user. Goodbye!")
    except Exception as e:
        print(f"\n❌ An error occurred: {e}")


if __name__ == "__main__":
    main()
