import requests
import json

def call_ai_api_httpx(prompt, api_key):

    # API endpoint
    url = 'https://api.openapi.com/v1/chat/completions'

    # Header
    header = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "gpt-3.5-turbo", 
        "messages": [
            {"role": "user", "content": prompt}
        ], 
        "temperature": .7
    }

    response = requests.post(url, headers = header, data=data, timeout=30)

    if response.status_code != 200:
        raise Exception(f"API error: {response.status_code} - {response.text}")
    
    result = response.json()

    return result['choices'][0]['message']['content']

