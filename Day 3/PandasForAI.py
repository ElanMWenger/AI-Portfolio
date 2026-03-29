import pandas as pd
from datetime import datetime

usage_log = []

def log_api_call(model, prompt_length, response_length, cost, response_time):

    usage_log.append({
        "timestamp": datetime.now(),
        "model": model,  
        "prompt_tokens": prompt_length, 
        "response_tokens": response_length, 
        "total_tokens": prompt_length + response_length,
        "cost": cost, 
        "response": response_time
    })

log_api_call('gpt-3.5-turbo', 50, 150, .0004, 2.1)
log_api_call('gpt-3.5-turbo', 100, 200, .009, 3.5)
log_api_call('gpt-3.5-turbo', 75, 125, .0004, 1.8)

df = pd.DataFrame(usage_log)

print(f"Total Cost: ${df["cost"].sum():.4f}")
print(f"Average response time: {df["response"].mean():.1f}s")
print(f"\n Cost by model: ")
print(df.groupby('model')['cost'].agg(['sum', 'mean', 'count']))