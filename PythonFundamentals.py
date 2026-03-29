# Data Structures For AI

messages = [
    {"role": "user", "content": "What is Python?"}, 
    {"role": "assistant", "content": "Python is a programming language"}
]

# Optimize for api cost

class ConversationHistory:
    def __init__(self, max_messages=10):
        self.messages = []
        self.max_messages = max_messages

    def add_message(self, role, content):

        self.messages.append({"role": role, "content": content})

        if len(self.messages) > self.max_messages: 
            self.messages.pop(0)

    def get_context(self): 
        return self.messages
    

# Using dictionaries to pick models

models = {
    "quick_task": {
        "name": "gpt-3.5-turbo",
        "max_tokens": 500,
        "temperature": .7,
        "cost_per_1k": 0.002
    }, 
    "complex_task": {
        "name": "gpt-4", 
        "max_tokens": 2000, 
        "temperature": 0.3, 
        "cost_per_1k": 0.03
    }
}

def select_model(task_type):

    if (task_type > 5):
        return models["complex_task"]
    else:
        return models["quick_task"]



# Using sets to avoid duplicate messages

processed_queries = set()

def should_process(query): 

    normalize_query = query.strip().lower()

    if (normalize_query in processed_queries):
        print(f"Already processed: {query}")
        return False
    
    processed_queries.add(query)
    return True

queries = ["What is Python?", "  What is Python?  ", "How to use sets?"]

for query in queries:
    if should_process(query):
        print(f"Processing query: {query}")

