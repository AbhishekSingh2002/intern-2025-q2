# Q2: Prompt Template with Variables - Tweet Generator

A reusable prompt template system for generating tweets with customizable topic, tone, and word count using the Gemini 2.0 Flash model.

## Features

- Configurable prompt template
- Multiple tone options (enthusiastic, informative, humorous, etc.)
- Word count control
- Three sample outputs included
- Error handling and fallback responses

## Setup

1. Clone this repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Copy `.env.example` to `.env` and add your Gemini API key:
   ```
   GEMINI_API_KEY=your_api_key_here
   ```
   Get a free API key from: https://aistudio.google.com/app/apikey

## Usage

Run the script to see sample tweets:
```bash
python src/main.py
```

### Example Usage in Code

```python
from main import TweetGenerator
import os
from dotenv import load_dotenv

load_dotenv()
generator = TweetGenerator(os.getenv("GEMINI_API_KEY"))

tweet = generator.generate_tweet(
    topic="artificial intelligence",
    tone="enthusiastic",
    max_words=25
)
print(tweet)
```

## Sample Outputs

The script generates 3 sample tweets with different configurations to demonstrate the template system.

## Testing

Run the test suite with:
```bash
pytest src/tests/ -v
```

## Dependencies

- Python 3.8+
- requests
- python-dotenv
- pytest (for testing)
