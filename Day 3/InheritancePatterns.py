class BasAI:

    def __init__(self, api_key):
        self.api_key=api_key
        self.usage_stats = {
            "total_calls": 0, 
            "total_tokens": 0, 
            "total_cost": 0.0
        }

    def _call_api(self, prompt):
        raise NotImplementedError("Subclasses must implement _call_api")
    
    def track_usage(self, tokens, cost):
        self.usage_stats['total_calls'] += 1
        self.usage_stats['total_tokens'] += tokens
        self.usage_stats['total_cost'] += cost

    def _get_stats(self):
        return self.usage_stats
    
class CodeAssistant: 

    def __init__(self, api_key): 
        super().__init__(api_key)
        self.language = "python"

    def _call_api(self, prompt):
        return f"API response for: {prompt[:50]}"
    
    def explain_code(self, code):
        prompt = f"Explain this {self.language} code: \n {code}"

        response = self._call_api(prompt)

        self.track_usage(tokens=100, cost=.0002)

        return response
    
    
