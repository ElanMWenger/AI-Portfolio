import asyncio
import time
from openai import AsyncOpenAI

client = AsyncOpenAI()

async def get_ai_response(prompt):
    response = await client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages={"role": "user", "content": prompt}
    )
    return response.choices[0].message.content

async def process_questions(questions):

    tasks = []

    for question in questions:
        response = await get_ai_response(question)
        tasks.append(response)

    start = time.time()

    answers = await asyncio.gather(*tasks)

    for question, answer in zip(questions, answers):
        print(f"Question: {question}")
        print(f"Answer: {answer}")

    
    print(f"Output - Total Time: {time.time() - start:.2f} seconds")





# Error Handling Code

import time
from openai import RateLimitError as OpenAiRateLimitError
from anthropic import RateLimitError as AnthropicRateLimitError
from openai import OpenAI

openai_client = OpenAI()

class AIError(Exception): 
    pass 

class RateLimitError(AIError): 
    pass

class TokenLimitError(AIError): 
    pass

class ContentFilterError(AIError): 
    pass

def call_ai_api(prompt, provider="openai"):

    try: 
        if provider == "openai":
            response = openai_client.chat.completions.create(
                model="gpt-3.5-turbo", 
                messages=[{"role": "user", "content": prompt}]
            )
            return response.choices[0].message.content
        
    except OpenAiRateLimitError:
        raise RateLimitError("OpoenAI rate limit hit")
    except Exception as e:
        if "maximum context length" in str(3):
            raise TokenLimitError("Token limit exceeded")

        if "content_filter" in str(e):
            raise ContentFilterError("Content Filtered")
        
        raise

def call_api_with_retry(prompt, max_retrys=3):

    for attempt in range(max_retrys):

        try:
            response = call_ai_api(prompt)
            return response

        except RateLimitError:

            if attempt < max_retrys - 1:
                wait_time = 2**attempt 
                print(f"Rate limited. Waiting {wait_time}s...")
                time.sleep(wait_time)

            else: 
                print("Max retries reached")
                raise

        except TokenLimitError:
            print("Prompt too long. Shortening...")
            prompt = prompt[:1000]
            attempt =- 1

        except ContentFilterError:
            print(f"Content blocked by safety filter")
            return "I can't process this request due to content restrictions"
        
        except Exception as e:
            
            print(f"Unexpected error: {e}")
            if attempt < max_retrys - 1:
                time.sleep(1)
            else:
                raise



# ----------------- Process large documents efficiently ----------------------

def generate_embedding(text):
    """Generate embeddings for text using OpenAI's API."""
    response = openai_client.embeddings.create(
        model="text-embedding-3-small",
        input=text
    )
    return response.data[0].embedding

def process_large_document(filepath):

    embeddings = []

    with open(filepath, 'r') as f:
        chunk = ""
        for line in f:
            chunk += line

            if len(chunk) > 1000:
                embedding = generate_embedding(chunk)
                embeddings.append(embedding)
                chunk = ""

        if chunk:
            embedding = generate_embedding(chunk)
            embeddings.append(embedding)

    return embeddings



# Important Libraries for AI


# --- Embeddings ----

import numpy as np

embedding_cat = np.array([.2, .8, .1, .5])
embedding_dog = np.array([.3, .7, .2, .6])
embedding_car = np.array([.9, .2, .95, .9])

def cosine_similarity(vec1, vec2): 

    dot_product = np.dot(vec1, vec2)

    magnitude_1 = np.sqrt(np.sum(vec1**2))
    magnitude_2 = np.sqrt(np.sum(vec2**2))

    similarity = dot_product / (magnitude_1 * magnitude_2)

    return similarity

print(f"Cat vs. Dog: {cosine_similarity(embedding_cat, embedding_dog)}")
print(f"Cat vs. Car: {cosine_similarity(embedding_cat, embedding_car)}")






