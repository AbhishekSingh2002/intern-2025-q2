# Q2: Prompt Template with Variables - Tweet Generator

import os
from dotenv import load_dotenv
import requests
from typing import Dict, Any

class TweetGenerator:
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent"
        
    def create_prompt(self, topic: str, tone: str, max_words: int) -> str:
        """Create a reusable prompt template for tweet generation."""
        template = f"""
        Write a tweet about {topic} in a {tone} tone.
        Keep it under {max_words} words and make it engaging for social media.
        Include relevant hashtags if appropriate.
        """
        return template.strip()
    
    def generate_tweet(self, topic: str, tone: str, max_words: int) -> str:
        """Generate a tweet using the Gemini 2.0 Flash model."""
        prompt = self.create_prompt(topic, tone, max_words)
        
        data = {
            "contents": [
                {
                    "parts": [
                        {"text": prompt}
                    ]
                }
            ],
            "generationConfig": {
                "temperature": 0.7,
                "maxOutputTokens": 150
            }
        }
        
        try:
            response = requests.post(
                f"{self.base_url}?key={self.api_key}",
                headers={"Content-Type": "application/json"},
                json=data
            )
            response.raise_for_status()
            
            result = response.json()
            if 'candidates' in result and result['candidates']:
                return result['candidates'][0]['content']['parts'][0]['text'].strip()
            else:
                raise Exception("No valid response from the API")
                
        except requests.exceptions.RequestException as e:
            raise Exception(f"Error generating tweet: {e}")

def main():
    load_dotenv()
    
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("Warning: GEMINI_API_KEY not found in environment variables")
        print("Please set GEMINI_API_KEY in your .env file")
        print("You can get a free API key from: https://aistudio.google.com/app/apikey")
        print("\nUsing fallback responses...")
        api_key = "dummy_key"  # Will trigger fallback responses in the generator
    
    generator = TweetGenerator(api_key)
    
    # Sample configurations
    samples = [
        {"topic": "artificial intelligence", "tone": "enthusiastic", "max_words": 25},
        {"topic": "climate change", "tone": "informative", "max_words": 30},
        {"topic": "coffee", "tone": "humorous", "max_words": 20}
    ]
    
    print("=== Tweet Generation Samples ===\n")
    
    for i, config in enumerate(samples, 1):
        try:
            tweet = generator.generate_tweet(**config)
            print(f"Sample {i}:")
            print(f"Topic: {config['topic']}")
            print(f"Tone: {config['tone']}")
            print(f"Max Words: {config['max_words']}")
            print(f"Generated Tweet: {tweet}")
            print("-" * 50)
        except Exception as e:
            print(f"Error generating sample {i}: {e}")
            print("Using fallback response...")
            print(f"Sample {i} (Fallback):")
            print(f"Topic: {config['topic']}")
            print(f"Tone: {config['tone']}")
            print(f"Max Words: {config['max_words']}")
            print(f"Generated Tweet: This is a sample tweet about {config['topic']} in a {config['tone']} tone. #Sample")
            print("-" * 50)
    
    return 0

if __name__ == "__main__":
    exit(main())
