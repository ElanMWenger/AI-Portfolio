import json
import os
from datetime import datetime
from pathlib import Path
from config import config
from openai import OpenAI
class UsageTracker: 

    def __init__(self, storage_path="./usage_data"):
        self.storage_path = Path(storage_path)
        self.storage_path.mkdir(exist_ok=True)

    
    def log_usage(self, provider, model, tokens_in, tokens_out, cost):

        log_file = self.storage_path / f"{datetime.now().strftime('%Y-%m')}_usage.jsonl"

        entry = {
            "timestamp": datetime.now().isoformat(), 
            "provider": provider, 
            "model": model, 
            "tokens_in": tokens_in, 
            "tokens_out": tokens_out, 
            "cost": cost, 
            "environment": os.getenv("ENVIRONMENT", "unknown")
        }

        with open(log_file, "a") as f:
            f.write(json.dumps(entry, f) + "\n")
            
        

    
    def get_monthly_total(self, year_month=None):

        if not year_month:
            year_month = datetime.now().strftime('%Y-%m')

        log_file = self.storage_path / f"{year_month}_usage.jsonl"

        if not log_file.exists():
            return 0.0
        
        total = 0.0

        with open(log_file, "r") as f: 

            for line in f:
                entry = json.loads(line)
                total += entry["cost"]

        return total
    


usage_tracker = UsageTracker()

# Global Usage Tracker

class UsageTracker: 
    def __init__(self, storage_path="./usage_data"):
        self.storage_path = Path(storage_path)
        self.storage_path.mkdir(exist_ok=True)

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

    def log_usage(self, provider, model, tokens_in, tokens_out, cost):

        log_file = self.storage_path / f"{datetime.now().strftime('%Y-%m')}_usage.jsonl"

        entry = {
            "timestamp": datetime.now().isoformat(), 
            "provider": provider, 
            "model": model, 
            "tokens_in": tokens_in, 
            "tokens_out": tokens_out, 
            "cost": cost, 
            "environment": os.getenv("ENVIRONMENT", "unknown")
        }

        with open(log_file, "a") as f:
            f.write(json.dumps(entry) + "\n")

            entry = {
            "timestamp": datetime.now().isoformat(), 
            "provider": provider, 
            "model": model, 
            "tokens_in": tokens_in, 
            "tokens_out": tokens_out, 
            "cost": cost, 
            "environment": os.getenv("ENVIRONMENT", "unknown")
        }
    def get_monthly_total(self, year_month=None):
        if not year_month:
            year_month = datetime.now().strftime('%Y-%m')
        log_file = self.storage_path / f"{year_month}_usage.jsonl"
        if not log_file.exists():
            return 0.0
        total = 0.0
        with open(log_file, "r") as f: 
            for line in f:
                entry = json.loads(line)
                total += entry["cost"]
        return total
    
# ------------- Using Usage Tracker In API Call

from decimal import Decimal
from openai import OpenAI, APIError, RateLimitError

client = OpenAI()
tracker = UsageTracker()

def calculate_cost(prompt_tokens: int, completion_tokens: int) -> Decimal: 

    COST_IN = Decimal(".03")
    COST_OUT = Decimal(".06")

    return (Decimal(prompt_tokens) / 1000 * COST_IN + Decimal(completion_tokens) / 1000 * COST_OUT).quantize(Decimal("0.0001"))

try:

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": "Hello!"}]
    )

    tracker.log_usage(
        provider="openai", 
        model="gpt-3.5-turbo", 
        tokens_in=response.usage.prompt_tokens,
        tokens_out=response.usage.completion_tokens, 
        cost=calculate_cost(response.usage.prompt_tokens, response.usage.completion_tokens)
    )

    total = tracker.get_monthly_total()
    
    if total > Decimal("50"):
        print(f"Warning: Monthly usage at ${total:.2f} exceeds budget!")

except (APIError, RateLimitError) as e:
    print("OpenAI API error: ",e)