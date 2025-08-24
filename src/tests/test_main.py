import pytest
from unittest.mock import patch, MagicMock
import os
import sys
import json
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from main import TweetGenerator

@pytest.fixture
def generator():
    return TweetGenerator("test_api_key")

def test_create_prompt(generator):
    prompt = generator.create_prompt("AI", "excited", 20)
    assert "AI" in prompt
    assert "excited" in prompt
    assert "20" in prompt

def test_generate_tweet_success(generator):
    with patch('main.requests.post') as mock_post:
        # Mock successful response
        mock_response = MagicMock()
        mock_response.json.return_value = {
            'candidates': [{
                'content': {
                    'parts': [{'text': 'AI is revolutionizing everything! #AI #Tech'}]
                }
            }]
        }
        mock_response.raise_for_status = MagicMock()
        mock_post.return_value = mock_response
        
        tweet = generator.generate_tweet("AI", "excited", 20)
        assert "AI" in tweet
        mock_post.assert_called_once()

def test_generate_tweet_api_error(generator):
    with patch('main.requests.post') as mock_post:
        mock_post.side_effect = Exception("API Error")
        
        with pytest.raises(Exception, match="Error generating tweet"):
            generator.generate_tweet("AI", "excited", 20)

def test_generate_tweet_empty_response(generator):
    with patch('main.requests.post') as mock_post:
        mock_response = MagicMock()
        mock_response.json.return_value = {'candidates': []}
        mock_response.raise_for_status = MagicMock()
        mock_post.return_value = mock_response
        
        with pytest.raises(Exception, match="No valid response"):
            generator.generate_tweet("AI", "excited", 20)
