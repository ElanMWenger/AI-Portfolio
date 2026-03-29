from config import config
from openai import OpenAI

client = OpenAI()

def generate_response(prompt):

    estimated_tokens = len(prompt.split()) * 1.3

    estimated_cost = calculate_cost(config.DEFAULT_MODEL, estimated_tokens)

    if estimated_cost > config.MAX_COST_PER_REQUEST:
        raise ValueError(f"Requests exceeds cost limit of ${estimated_cost:.2f}")
    
    try:
        response = client.chat.completions.create(
            model = config.DEFAULT_MODEL, 
            messages = [{"role": "user", "content": prompt}], 
            max_tokens = config.MAX_TOKENS,
            temperature=config.TEMPERATURE,
            timeout=config.API_TIMOUT
        )
        return response

    except Exception as e:
        if config.FALLBACK_MODEL:

            response = client.chat.completions.create(
                model=config.FALLBACK_MODEL,
                messages=[{"role": "user", "content": prompt}], 
                max_tokens=config.MAX_TOKENS,
                temperature=config.TEMPERATURE,
            )
            return response
        raise