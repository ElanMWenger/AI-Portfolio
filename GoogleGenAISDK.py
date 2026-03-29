from google import genai
import os
from google.api_core.exceptions import GoogleAPIError

client = genai.Client()

try: 
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        config="Explain what an API is",
        safety_settings={"harrassment": "block_none"},
        generation_config={"temperature": 0.7}
    )
except GoogleAPIError as e:
    print(f"An error occurred while making the API request: {e.code} - {e.message}")